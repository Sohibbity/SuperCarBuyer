"""
Main entry point for the Agentic Car Buyer Assistant.

Pipeline:
1. Collect user search parameters (car preference, location, radius)
2. Call LLM to get vehicle recommendations
3. Map LLM suggestions to canonical models
4. Retrieve vehicle listings from MarketCheck
5. Parse and present results to user
"""
import asyncio
import logging
import os
from datetime import datetime

from dotenv import load_dotenv

from Models.VehicleSalesListingParser import VehicleSalesListingParser
from UserInputHandler import UserInputHandler, SearchParameters
from Utils.Helpers import log_stage
from VehicleRecommender.VehicleSuggester import VehicleSuggester
from VehicleRecommender.LlmClientWrapper import LlmClientWrapper
from VehicleRecommender.VehicleModelMapper import VehicleModelMapper
from VehicleDataProvider.MarketCheckClient import MarketCheckClient

from Models.VehicleInfo import VehicleInfo
from Utils.LoggingConfig import configure_logging
from VehicleSearcher.VehicleListingRetriever import VehicleListingRetriever

# Load environment variables
load_dotenv()

# Configure logging
configure_logging(level=logging.INFO)
logger = logging.getLogger(__name__)


async def main():
    """Main entry point for car search assistant."""
    try:
        # Step 1: Collect user inputs
        logger.info("Initializing Car Buyer Assistant...")
        input_handler = UserInputHandler()
        search_params = input_handler.collect_search_parameters()

        # Step 2: Initialize LLM client
        llm_client = LlmClientWrapper(
            endpoint_api_key=os.getenv("LLM_API_KEY"),
            llm_endpoint=os.getenv("LLM_ENDPOINT"),
            model_name=os.getenv("LLM_MODEL_NAME"),
        )

        # Step 3: Get vehicle recommendations from LLM
        logger.info("🤖 Generating vehicle recommendations...")
        vehicle_suggester = VehicleSuggester(llm_client)
        start_time_vehicle_suggestions = datetime.now()
        raw_recommendations = vehicle_suggester.call_llm_for_vehicle_recommendations(search_params.car_preference)
        log_stage("LLM Vehicle Suggestions", start_time=start_time_vehicle_suggestions)
        vehicle_recommendations = VehicleInfo.deserialize_and_map_to_vehicle_info(
            raw_recommendations
        )
        if not vehicle_recommendations:
            logger.warning("No vehicle recommendations generated")
            return

        # Step 4: Map LLM suggestions to canonical models
        logger.info("🔍 Validating models against inventory...")
        market_check_client = MarketCheckClient()
        vehicle_mapper = VehicleModelMapper(llm_client, market_check_client)

        start_time_vehicle_mapping = datetime.now()
        mapped_vehicles = vehicle_mapper.map_llm_suggested_vehicle_model_to_canonical_vehicle_model(
            vehicle_recommendations
        )
        log_stage("LLM Vehicle Mapping", start_time=start_time_vehicle_mapping)

        if not mapped_vehicles:
            logger.warning("Failed to map any vehicles")
            return

        # Step 5: Retrieve listings from MarketCheck
        logger.info("🔎 Searching for available listings...")
        listing_retriever = VehicleListingRetriever(market_check_client)

        start_time_vehicle_listing_retrieval = datetime.now()
        tasks = []
        for vehicle_info in mapped_vehicles:
            task = asyncio.wait_for(asyncio.create_task(asyncio.to_thread(
                listing_retriever.retrieve_vehicle_search_listings,
                vehicle_info,
                search_params.zip_code,
                search_params.search_radius_miles,
            )
            ), .5)
            tasks.append(task)

        try:
            results = await asyncio.gather(*tasks)
            all_listings = {
                (vehicle.make, vehicle.actual_model): result
                for vehicle, result in zip(mapped_vehicles, results)
            }
        except asyncio.TimeoutError:
            logger.info(f"request timed out retrieving vehicle sales listings, returning empty dict")
            return {}

        log_stage("Retrieving Vehicle Sales Listings", start_time=start_time_vehicle_listing_retrieval)

        # Step 6: Parse listings
        logger.info("📊 Parsing listings...")
        parser = VehicleSalesListingParser()
        parsed_vehicle_listings = parser.flatten_all_marketcheck_results(all_listings)
        logger.info(f"✅ Found {len(parsed_vehicle_listings)} total listings")
        [print(listing) for listing in parsed_vehicle_listings]

        logger.info("✅ Search complete!")

    except Exception as e:
        logger.error(f"❌ Fatal error: {e}", exc_info=True)
        raise

    log_stage("Super Car Buyer Experience E2E RunTime", start_time=start_time_vehicle_suggestions)

if __name__ == "__main__":
    asyncio.run(main())