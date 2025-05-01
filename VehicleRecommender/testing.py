from VehicleDataProvider.MarketCheckClient import MarketCheckClient

market_check_client = MarketCheckClient()

test_calling_inventory_api = market_check_client.retrieve_vehicle_listings()
print(test_calling_inventory_api)
