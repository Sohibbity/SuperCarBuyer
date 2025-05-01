from VehicleDataProvider.MarketCheckClient import MarketCheckClient
from models.VehicleInfo import VehicleInfo


class VehicleListingRetriever:
    def __init__(self, market_check_client: MarketCheckClient):
        self.market_check_client = market_check_client

    def retrieve_vehicle_search_listings(self, vehicle_info: VehicleInfo) -> dict:
        # TODO() add logging for when vehicles are dropped
        #  i.e we passed 5 vehicles, 50 per vehicle should get 250 search results (expected)
        #  but only returned 150 - needs more thought though because what if the area we
        #  search for doesnt even have 50 available listings
        return self.market_check_client.retrieve_vehicle_listings(vehicle_info)
