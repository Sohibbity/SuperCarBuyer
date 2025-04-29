import requests

from VehicleSearcher.models import VehicleInfo


class MarketCheckApiClient:
    def __init__(self, endpoint: str):
        self.endpoint = endpoint
    # Leaving Debug prints here
    # TODO() implement logging
    def call_api(self, vehicle_info_list: list[VehicleInfo]) -> list[str]:
        results: [str] = []
        for vehicle in vehicle_info_list:
            make = vehicle.make
            model = vehicle.llm_suggested_model
            print("make:" f"{make}")
            print("model:" f"{model}")
            url = self.endpoint
            params = {
                # "api_key": "hlFuqeTLlFBA8t2S6WXoKBaNo6OcLOIi",  for soheebyw@gmail.com Limit exceeded
                "api_key": "G3dpTeCJ6U9IHv1vUztiw8lh860vbA8v", # for soheebyw@icloud.com
                "year": "2025",
                "make": make,
                # "model": model,
                "field": "model",
                "input": ""
            }
            response = requests.get(url, params=params)
            results.append(response.json())
        return results
