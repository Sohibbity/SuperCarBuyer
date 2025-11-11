from dotenv import load_dotenv
import os
from typing import Any, TypedDict

from VehicleDataProvider.MarketCheckClient import MarketCheckClient
from VehicleRecommender.LlmClientWrapper import LlmClientWrapper
from VehicleRecommender.VehicleModelMapper import VehicleModelMapper
from VehicleRecommender.VehicleSuggester import VehicleSuggester
from VehicleSearcher.VehicleListingRetriever import VehicleListingRetriever

# Load environment variables from .env file
load_dotenv()


class ClientsDict(TypedDict):
    vehicle_suggester: VehicleSuggester
    vehicle_model_mapper: VehicleModelMapper
    vehicle_listings_retriever: VehicleListingRetriever


class ClientHelper:
    """
    Factory for initializing all client dependencies.

    Loads configuration from environment variables to support different
    deployment environments (dev, staging, production).
    """

    @staticmethod
    def return_clients() -> ClientsDict:
        """Initialize and return all required clients."""
        llama_llm_client_wrapper = LlmClientWrapper(
            endpoint_api_key=os.getenv("LLM_API_KEY"),
            llm_endpoint=os.getenv("LLM_ENDPOINT"),
            model_name=os.getenv("LLM_MODEL_NAME")
        )

        vehicle_suggester = VehicleSuggester(llm_client_wrapper=llama_llm_client_wrapper)
        market_check_client = MarketCheckClient()
        vehicle_model_mapper = VehicleModelMapper(
            llm_client_wrapper=llama_llm_client_wrapper,
            market_check_client=market_check_client
        )
        vehicle_listing_retriever = VehicleListingRetriever(market_check_client=market_check_client)

        return {
            'vehicle_suggester': vehicle_suggester,
            'vehicle_model_mapper': vehicle_model_mapper,
            'vehicle_listings_retriever': vehicle_listing_retriever,
        }
