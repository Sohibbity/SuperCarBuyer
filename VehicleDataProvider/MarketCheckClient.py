"""
MarketCheckClient: Integration with MarketCheck vehicle inventory API.

MarketCheck provides real-time vehicle listing data from thousands of dealerships.
This client abstracts API interactions and makes it easy to extend with new endpoints.

Setup: Sign up for free trial at https://www.marketcheck.com (500 requests/month)
"""

import logging
import os

import requests

from VehicleDataProvider.DataProviderConstants import AUTOCOMPLETE_ENDPOINT, VEHICLE_LISTING_ENDPOINT, PARAM_MAKE, \
    PARAM_MODEL, PARAM_ZIP, PARAM_RADIUS, PARAM_START, PARAM_ROWS, PARAM_FIELD, PARAM_INPUT, PARAM_API_KEY, PARAM_YEAR
from Models import VehicleInfo

logger = logging.getLogger(__name__)


class MarketCheckClient:
    """
    Client for querying MarketCheck vehicle inventory APIS
    """


    def __init__(self):
        pass
        # TODO This should be user driven, but for right now we're hardcoding


    def retrieve_vehicle_listings(self, vehicle_info: VehicleInfo, zip_code: str, radius_miles: int) -> dict:
        """
        Retrieve vehicle listings for a specific make/model from MarketCheck.

        Args:
            vehicle_info: VehicleInfo with validated make and actual_model
            zip_code: User's search location (5-digit ZIP code)
            radius_miles: Search radius in miles (max 500)

        Returns:
            dict: MarketCheck API response with listings
        """
        search_params = {
            PARAM_MAKE: vehicle_info.make,
            PARAM_MODEL: vehicle_info.actual_model,
            PARAM_ZIP: zip_code,
            PARAM_RADIUS: radius_miles,
            PARAM_START: 0,
            PARAM_ROWS: 50,
        }
        response = self._call_api(VEHICLE_LISTING_ENDPOINT, params=search_params)
        return response


    def retrieve_accurate_vehicle_model_information(self, vehicle_info_list: list[VehicleInfo]) -> list[dict]:
        results: list[dict] = []
        for vehicle in vehicle_info_list:
            logger.debug(f"make: {vehicle.make}")
            logger.debug(f"model: {vehicle.llm_suggested_model}")
            model_params = {
                PARAM_MAKE: vehicle.make,
                PARAM_FIELD: "model",
                PARAM_INPUT: "",
            }
            result = self._call_api(AUTOCOMPLETE_ENDPOINT, model_params)
            results.append(result)
        return results


    def _call_api(self, endpoint: str, params: dict) -> dict:
        """
        Central wrapper for all MarketCheck API requests.

        This design pattern makes it easy to extend with new endpoints.
        Just pass the endpoint URL and params; the wrapper handles auth,
        error handling, and response parsing.

        Future Endpoints:
            - /search/count (inventory size estimates)
            - /build/specs (detailed build info)
            - /compare (vehicle comparison)

        Args:
            endpoint: Full MarketCheck API endpoint URL
            params: Query parameters (merged with base params).

        Returns:
            dict: Parsed JSON response
        """
        final_params = {**self._base_params(), **params}
        response = requests.get(endpoint, params=final_params)
        response.raise_for_status()
        return response.json()


    def _base_params(self) -> dict:
        return {
            # TODO: API Key should be passed at client init, not per API runtime Call.
            PARAM_API_KEY: os.getenv("MARKET_CHECK_API_KEY"),
            PARAM_YEAR: "2025",
        }