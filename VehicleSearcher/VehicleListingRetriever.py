"""
VehicleListingRetriever: Retrieves vehicle listings from MarketCheck API.

Handles the integration between vehicle recommendations and MarketCheck inventory,
passing through user search parameters (location, radius).
"""
from datetime import datetime

from ClientFactory import ClientFactory
from VehicleDataProvider.MarketCheckClient import MarketCheckClient
from Models.VehicleInfo import VehicleInfo


class VehicleListingRetriever:
    """
    Retrieves vehicle listings for recommended vehicles from MarketCheck.

    TODO:
        - Add logging for dropped results (expected vs actual count)
    """

    def __init__(self, client_factory: ClientFactory):
        self.client_factory = client_factory

    def retrieve_vehicle_search_listings(
            self,
            vehicle_info: VehicleInfo,
            zip_code: str,
            radius_miles: int
    ) -> dict:
        return self.client_factory.market_check_client.retrieve_vehicle_listings(
            vehicle_info=vehicle_info,
            zip_code=zip_code,
            radius_miles=radius_miles
        )
