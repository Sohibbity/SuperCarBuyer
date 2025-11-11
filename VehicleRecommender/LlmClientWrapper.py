"""
LlmClientWrapper: Provider-agnostic wrapper for OpenAI-compatible LLM clients.

This module abstracts LLM interactions behind a single interface, enabling
seamless provider swaps (Databricks, Hugging Face, etc.) without changing
application code.

Supported Providers:
    - Databricks Model Serving
    - Hugging Face Inference API
    - Any OpenAI-compatible endpoint

Setup: Configure LLM_API_KEY, LLM_ENDPOINT, and LLM_MODEL_NAME in .env
"""

import logging
from openai import OpenAI

logger = logging.getLogger(__name__)


class LlmClientWrapper:
    """
    Reusable wrapper for OpenAI-compatible LLM clients.

    Abstracts provider-specific details (endpoints, authentication) so callers
    can treat all LLM providers uniformly. Designed as a dependency to be
    injected into classes that need LLM capabilities.

    Args:
        endpoint_api_key: Authentication token for the LLM provider
        llm_endpoint: Base URL for the LLM service
        model_name: Model identifier (varies by provider)
    """

    def __init__(self, endpoint_api_key: str, llm_endpoint: str, model_name: str):
        self.endpoint_api_key = endpoint_api_key
        self.llm_endpoint = llm_endpoint
        self.model_name = model_name

        # Initialize OpenAI-compatible client with sensible defaults
        self.client = OpenAI(
            base_url=self.llm_endpoint,
            api_key=self.endpoint_api_key,
            max_retries=1,
            timeout=5
        )

        logger.info(f"Initialized LLM client: {model_name}")
