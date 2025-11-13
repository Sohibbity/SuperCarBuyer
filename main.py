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
from datetime import datetime

from dotenv import load_dotenv

from ClientFactory.ClientFactory import ClientFactory
from Models.VehicleSalesListingParser import VehicleSalesListingParser
from UserInputHandler import UserInputHandler
from Utils.Helpers import log_stage
from VehicleRecommender.VehicleModelMapper import VehicleModelMapper
from VehicleRecommender.VehicleSuggester import VehicleSuggester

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

        # Client Initialization
        client_factory = ClientFactory()

        vehicle_suggester = VehicleSuggester(client_factory = client_factory)
        vehicle_sales_retriever = VehicleListingRetriever(client_factory = client_factory)
        canonical_vehicle_model_mapper = VehicleModelMapper(client_factory = client_factory)

        # Step 3: Get vehicle recommendations from LLM
        logger.info("🤖 Generating vehicle recommendations...")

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

        start_time_vehicle_mapping = datetime.now()

        # Async Mapper Implementation has little to no impact for local development
        # As OpenSearch runs on local Docker container
        # But is necessary to minimize latency when deployed elsewhere
        map_vehicle_tasks = []

        for vehicle_info in vehicle_recommendations:
            task = asyncio.wait_for(asyncio.create_task(
                asyncio.to_thread(canonical_vehicle_model_mapper.map_llm_suggested_model_to_canonical_model,
                                  vehicle_info,
                                  )
            ),.75)
            map_vehicle_tasks.append(task)

        mapped_vehicles = await asyncio.gather(*map_vehicle_tasks)

        log_stage("OpenSearch Vehicle Mapping", start_time=start_time_vehicle_mapping)
        for updated_vehicle in mapped_vehicles:
            print(updated_vehicle)

        if not mapped_vehicles:
            logger.warning("Failed to map any vehicles")
            return

        # Step 5: Retrieve listings from MarketCheck
        logger.info("🔎 Searching for available listings...")


        start_time_vehicle_listing_retrieval = datetime.now()
        sales_retriever_tasks = []
        for vehicle_info in mapped_vehicles:
            task = asyncio.wait_for(asyncio.create_task(asyncio.to_thread(
                vehicle_sales_retriever.retrieve_vehicle_search_listings,
                vehicle_info,
                search_params.zip_code,
                search_params.search_radius_miles,
            )
            ), 1)
            sales_retriever_tasks.append(task)

        try:
            results = await asyncio.gather(*sales_retriever_tasks)
            all_listings = {
                (vehicle.make, vehicle.canonical_vehicle_model): result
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