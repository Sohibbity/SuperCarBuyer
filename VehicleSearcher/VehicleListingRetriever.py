"""
VehicleListingRetriever: Retrieves vehicle listings from MarketCheck API.

Handles the integration between vehicle recommendations and MarketCheck inventory,
passing through user search parameters (location, radius).
"""
from datetime import datetime

from VehicleDataProvider.MarketCheckClient import MarketCheckClient
from Models.VehicleInfo import VehicleInfo


class VehicleListingRetriever:
    """
    Retrieves vehicle listings for recommended vehicles from MarketCheck.

    TODO:
        - Add logging for dropped results (expected vs actual count)
    """

    def __init__(self, market_check_client: MarketCheckClient):
        self.market_check_client = market_check_client

    def retrieve_vehicle_search_listings(
            self,
            vehicle_info: VehicleInfo,
            zip_code: str,
            radius_miles: int
    ) -> dict:
        return self.market_check_client.retrieve_vehicle_listings(
            vehicle_info=vehicle_info,
            zip_code=zip_code,
            radius_miles=radius_miles
        )