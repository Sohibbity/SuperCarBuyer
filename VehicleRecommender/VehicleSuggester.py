"""
VehicleSuggester: LLM-based vehicle recommendation engine.

Queries an LLM with structured prompts to generate tailored vehicle recommendations
compatible with MarketCheck API. Uses OpenAI-compatible clients for provider flexibility
(Databricks, HuggingFace, other major inference provider.).

Current Limitations (Proof of Concept):
    - Recommends up to 10 vehicles per search to conserve MarketCheck API quota
    - MarketCheck trial account has 500 requests/month limit
"""
import logging
from datetime import datetime

from ClientFactory import ClientFactory
from Enums.Enums import LLMMessageRole
from VehicleRecommender import LlmClientWrapper
from VehicleRecommender.Config.PromptConstants import VEHICLE_BASE_PROMPT_PATH
from Models.VehicleInfo import VehicleInfo
from Utils.Helpers import load_prompt, llm_retry_on_parse_error

logger = logging.getLogger(__name__)


class VehicleSuggester:
    """
    Generates vehicle recommendations using an LLM with structured output.

    Although LLM calls use structured JSON schema enforcement to ensure consistent,
    parseable outputs, there is still a small chance the LLM output is incorrect.
    To minimize parsing issues, including a special decorator to retry for malformed JSON outputs.
    """
    def __init__(self, client_factory: ClientFactory):
        self.client_factory = client_factory
        self.base_prompt = load_prompt(VEHICLE_BASE_PROMPT_PATH)


    @llm_retry_on_parse_error(max_retries=3, return_type="string")
    def call_llm_for_vehicle_recommendations(self, user_request: str) -> str:
        logger.info("Starting API Call" f"[{datetime.now()}]")
        # TODO: Wrap chat.completions.create in readable function with enums
        # TODO: Filter to only recommend NEW vehicles for current model year
        try:
            response = self.client_factory.llm_client_wrapper.client.chat.completions.create(
                model=self.client_factory.llm_client_wrapper.model_name,
                messages=[
                    {
                        "role": LLMMessageRole.SYSTEM.value,
                        "content": self.base_prompt,
                    },
                    {
                        "role": LLMMessageRole.USER.value,
                        "content": user_request
                    }
                ],
                max_tokens=700,
                response_format=VehicleInfo.response_schema(),
                stream=False
            )
            logger.info("Ending API Call" f"[{datetime.now()}]")
            return response.choices[0].message.content
        except Exception as e:
            # TODO: Update more specific exception handling (JSONDecodeError, APIError, etc.)
            end_time = datetime.now()
            logger.error(f" LLM API call failed: {e} | total time elapsed: {end_time - datetime.now()}")
            return ''
