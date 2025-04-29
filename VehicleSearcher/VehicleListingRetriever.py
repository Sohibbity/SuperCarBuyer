from VehicleDataProvider.MarketCheckClient import MarketCheckClient


class VehicleListingRetriever:
    def __init__(self, market_check_client: MarketCheckClient):
        self.market_check_client = market_check_client



        def retrieve_vehicle_search_listings(list)

            # import requests
    #
    # url = "https://mc-api.marketcheck.com/v2/search/car/active"
    # params = {
    #     # "api_key": "hlFuqeTLlFBA8t2S6WXoKBaNo6OcLOIi",
    #     "api_key": "G3dpTeCJ6U9IHv1vUztiw8lh860vbA8v",  # for soheebyw@icloud.com
    #     "year": "2025",
    #     "make": "mercedes-benz",
    #     "model": "GLS",
    #     # "trim": "Base",
    #     "zip": 48187,
    #     "radius":  99,
    #     "start": 0,
    #     "rows": 1,
    # }
    #
    # response = requests.get(url, params=params)
    #
    # print(response.json())
    # #  r, AWD'), VehicleInfo(make='Mercedes-Benz', model='GLS', trim='450 4MATIC', estimated_
    #
    # # Sample (Verified that it works CURL request)
    # # curl
    # # --location -g
    # # 'https://mc-api.marketcheck.com/v2/search/car/active?api_key=hlFuqeTLlFBA8t2S6WXoKBaNo6OcLOIi&year=2024&make=ford'
