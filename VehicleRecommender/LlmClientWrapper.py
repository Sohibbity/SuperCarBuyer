"""
LlmClientWrapper: AWS Bedrock Claude client wrapper.

Provides OpenAI-compatible interface for Claude models on AWS Bedrock.
"""

import logging
import json
import boto3

logger = logging.getLogger(__name__)


class LlmClientWrapper:
    """
    Wrapper for AWS Bedrock Claude models with OpenAI-compatible interface.

    TEMPORARY IMPLEMENTATION:
    This wrapper exists to maintain compatibility with our existing OpenAI-style
    API calls while experimenting with Bedrock. Previous implementation used
    OpenAI-compatible providers (Databricks Model Serving, HuggingFace).

    The transformation layer adds overhead and complexity. For production:
    - If staying with Bedrock: Refactor to use boto3 bedrock-runtime client directly
    - If reverting to OpenAI-compatible providers: Remove Bedrock-specific code

    Args:
        model_name: Claude model identifier (default: Sonnet 4)
        aws_region: AWS region (default: us-east-1)
    """

    def __init__(self, model_name: str = None, aws_region: str = "us-east-1"):
        self.client = boto3.client(
            service_name='bedrock-runtime',
            region_name=aws_region
        )
        self.model_name = model_name or "us.anthropic.claude-sonnet-4-20250514-v1:0"
        logger.info(f"Initialized Bedrock client: {self.model_name}")

    def chat_completions_create(self, messages: list, response_format=None, **kwargs):
        """
        OpenAI-compatible chat completion interface.

        Args:
            messages: List of message dicts with 'role' and 'content'
            response_format: Optional JSON schema for structured output
            **kwargs: Additional parameters (max_tokens, temperature)

        Returns:
            Response object with .choices[0].message.content
        """
        max_tokens = kwargs.get('max_tokens', 4096)
        temperature = kwargs.get('temperature')

        # Separate system messages from conversation
        system_content = None
        filtered_messages = []

        for msg in messages:
            if msg['role'] == 'system':
                system_content = msg['content']
            else:
                filtered_messages.append(msg)

        # Build request
        body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": max_tokens,
            "messages": filtered_messages
        }

        if temperature is not None:
            body["temperature"] = temperature

        if system_content:
            body['system'] = system_content

        # Add JSON schema instruction if provided
        if response_format:
            schema = self._extract_schema(response_format)
            if schema:
                schema_prompt = f"\n\nReturn valid JSON matching this schema:\n\n{json.dumps(schema, indent=2)}\n\nReturn ONLY the JSON object."
                body['system'] = (body.get('system', '') + schema_prompt).strip()

        # Call Bedrock
        response = self.client.invoke_model(
            modelId=self.model_name,
            body=json.dumps(body)
        )

        result = json.loads(response['body'].read())

        # Return OpenAI-compatible response
        return self._create_response(
            content=result['content'][0]['text'],
            input_tokens=result['usage']['input_tokens'],
            output_tokens=result['usage']['output_tokens']
        )

    def _extract_schema(self, response_format):
        """Extract JSON schema from response_format"""
        if isinstance(response_format, dict):
            return response_format.get('json_schema', {}).get('schema') or response_format.get('schema')
        return None

    def _create_response(self, content, input_tokens, output_tokens):
        """Create OpenAI-compatible response object"""

        class Message:
            def __init__(self, content):
                self.content = content

        class Choice:
            def __init__(self, message):
                self.message = message

        class Usage:
            def __init__(self, prompt_tokens, completion_tokens):
                self.prompt_tokens = prompt_tokens
                self.completion_tokens = completion_tokens
                self.total_tokens = prompt_tokens + completion_tokens

        class Response:
            def __init__(self, content, input_tokens, output_tokens):
                self.choices = [Choice(Message(content))]
                self.usage = Usage(input_tokens, output_tokens)

        return Response(content, input_tokens, output_tokens)