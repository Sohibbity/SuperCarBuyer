import requests

from VehicleDataProvider.Constants import AUTOCOMPLETE_ENDPOINT, API_KEY_TWO, VEHICLE_LISTING_ENDPOINT, PARAM_MAKE, \
    PARAM_MODEL, PARAM_ZIP, PARAM_RADIUS, PARAM_START, PARAM_ROWS, PARAM_FIELD, PARAM_INPUT, PARAM_API_KEY, PARAM_YEAR
from models import VehicleInfo


# Leaving Debug prints here
# TODO() implement logging
# TODO() move this out into its own package

class MarketCheckClient:
    def __init__(self):
        pass
    # Todo() This should be user driven, but for right now we're hardcoding
    def retrieve_vehicle_listings(self, vehicle_info: VehicleInfo) -> dict:
        search_params = {
            PARAM_MAKE: vehicle_info.make,
            PARAM_MODEL: vehicle_info.actual_model,
            PARAM_ZIP: 48187,
            PARAM_RADIUS: 99,
            PARAM_START: 0,
            PARAM_ROWS: 50,
        }
        response = self._call_api(VEHICLE_LISTING_ENDPOINT, params=search_params)
        return response

    def retrieve_accurate_vehicle_model_information(self, vehicle_info_list: list[VehicleInfo]) -> list[dict]:
        results: list[dict] = []
        for vehicle in vehicle_info_list:
            print(f"make: {vehicle.make}")
            print(f"model: {vehicle.llm_suggested_model}")
            model_params = {
                PARAM_MAKE: vehicle.make,
                PARAM_FIELD: "model",
                PARAM_INPUT: "",
            }
            result = self._call_api(AUTOCOMPLETE_ENDPOINT, model_params)
            results.append(result)
        return results

    def _call_api(self, endpoint: str, params: dict) -> dict:
        final_params = {**self._base_params(), **params}
        response = requests.get(endpoint, params=final_params)
        response.raise_for_status()
        return response.json()

    def _base_params(self) -> dict:
        return {
            PARAM_API_KEY: API_KEY_TWO,
            PARAM_YEAR: "2025",
        }
