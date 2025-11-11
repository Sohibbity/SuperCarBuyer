from datetime import datetime
from functools import cached_property

from dotenv import load_dotenv
import os

from VehicleDataProvider.MarketCheckClient import MarketCheckClient
from VehicleRecommender.LlmClientWrapper import LlmClientWrapper

# Load environment variables from .env file
load_dotenv()

class ClientFactory:
    """
    Lazy-initialized factory for external API clients.

    Clients are created on first access and cached for reuse.
    """

    @cached_property
    def llm_client_wrapper(self) -> LlmClientWrapper:
        return LlmClientWrapper(
            endpoint_api_key=os.getenv("LLM_API_KEY"),
            llm_endpoint=os.getenv("LLM_ENDPOINT"),
            model_name=os.getenv("LLM_MODEL_NAME")
        )

    @cached_property
    def market_check_client(self):
        return MarketCheckClient()


