import requests

from VehicleSearcher.utils import VehicleInfo


class VehicleTrimMapper:

    def map_correct_vehicle_models(self, raw_suggested_vehicle_trims: list[VehicleInfo]):
        first_trim_for_test = raw_suggested_vehicle_trims[0]
        # call Autocomplete API
        corrected_trims = self.call_api(first_trim_for_test)
        return corrected_trims


    # We need to design this API call better
    def call_api(self, vehicle_info: VehicleInfo) -> str:
        make = vehicle_info.make
        model = vehicle_info.llm_suggested_model
        print("make:" f"{make}")
        print("model:" f"{model}")
        model = vehicle_info.llm_suggested_model
        url = "https://mc-api.marketcheck.com/v2/search/car/auto-complete"
        params = {
            "api_key": "hlFuqeTLlFBA8t2S6WXoKBaNo6OcLOIi",
            "year": "2025",
            "make": make,
            # "model": model,
            "field": "model",
            "input": ""
        }
        response = requests.get(url, params=params)
        # print("test response in the api caller here:" f"{response.json()}")
        return response.json()

    def call_light_weight_model_to_fix_models(self):
