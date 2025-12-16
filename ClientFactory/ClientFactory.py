import os
from datetime import datetime
from functools import cached_property
from dotenv import load_dotenv
from opensearchpy import OpenSearch

from Config.Constants import OPENSEARCH_HOST_NAME, OPEN_SEARCH_DEFAULT_PORT
from VehicleDataProvider.MarketCheckClient import MarketCheckClient
from VehicleRecommender.LlmClientWrapper import LlmClientWrapper

load_dotenv()


class ClientFactory:
    """Factory for creating service clients."""

    @cached_property
    def open_search_client(self):
        print(f"opensearch client init time {datetime.now()}")
        return OpenSearch(
            hosts=[{'host': OPENSEARCH_HOST_NAME, 'port': OPEN_SEARCH_DEFAULT_PORT}],
            use_ssl=False
        )

    @cached_property
    def market_check_client(self):
        return MarketCheckClient()

    def create_llm_client(self):
        """Create Bedrock LLM client"""
        return LlmClientWrapper(
            model_name=os.getenv("LLM_MODEL_NAME", "us.anthropic.claude-sonnet-4-20250514-v1:0"),
            aws_region=os.getenv("AWS_REGION", "us-east-1")
        )