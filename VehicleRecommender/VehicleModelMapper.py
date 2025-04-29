import json

from VehicleDataProvider.MarketCheckClient import MarketCheckClient
from VehicleRecommender import LlmClientWrapper
from VehicleRecommender.config.constants import VEHICLE_MAPPER_PROMPT_PATH
from VehicleRecommender.models import VehicleInfo
from VehicleRecommender.utils.Helpers import load_prompt

RESPONSE_FORMAT_FOR_ACTUAL_MODEL = {
    "type": "json_schema",
    "json_schema": {
        "name": "correct_vehicle_model_name",
        "description": "Corrects a suggested vehicle model name into a valid model name.",
        "schema": {
            "type": "object",
            "properties": {
                "actual_model": {"type": "string"}
            },
            "required": ["actual_model"]
        },
        "strict": True
    }
}
# TODO() there is likely a better way to map instead of relying on array indexing
class VehicleModelMapper:
    def __init__(self, llm_client_wrapper: LlmClientWrapper, market_check_client: MarketCheckClient):
        self.llm_client_wrapper = llm_client_wrapper
        self.market_check_client = market_check_client

    def map_llm_suggested_vehicle_model_to_actual_vehicle_model(self, raw_vehicle_info: list[VehicleInfo]) -> list[VehicleInfo]:
        available_models = self._retrieve_source_of_truth_vehicle_models(raw_vehicle_info)
        llm_corrected_models = self._call_llm_for_corrected_models(raw_vehicle_info, available_models)
        formatted_corrected_models = [json.loads(raw_model) for raw_model in llm_corrected_models]
        vehicle_info_with_actual_model = self._add_actual_vehicle_make_to_vehicle_info(raw_vehicle_info, formatted_corrected_models)
        return vehicle_info_with_actual_model

    def _retrieve_source_of_truth_vehicle_models(self, raw_vehicle_info: list[VehicleInfo]) -> list[dict]:
        available_models = self.market_check_client.retrieve_accurate_vehicle_model_information(vehicle_info_list = raw_vehicle_info)
        return available_models

    def _call_llm_for_corrected_models(self, raw_vehicle_info: list[VehicleInfo],
                                       available_models: list[dict]) -> list[str]:
        corrected_models = []
        for raw_vehicle, actual_models_for_vehicle_make in zip(raw_vehicle_info,
                                                               available_models):
            mapper_prompt = load_prompt(VEHICLE_MAPPER_PROMPT_PATH)
            response = self.llm_client_wrapper.client.chat.completions.create(
                model=self.llm_client_wrapper.model_name,
                messages=[
                    {
                        "role": "system",
                        "content": mapper_prompt,
                    },
                    {
                        "role": "user",
                        "content": "here list of available vehicle models:" f" [{actual_models_for_vehicle_make["terms"]}]",
                    },
                    {
                        "role": "user",
                        "content": "here is the raw vehicle model:" f" [{raw_vehicle}]",
                    },

                ],
                max_tokens=500,
                response_format= RESPONSE_FORMAT_FOR_ACTUAL_MODEL,

                stream=False,
            )
            model_chosen = response.choices[0].message.content
            corrected_models.append(model_chosen)
        return corrected_models

    def _add_actual_vehicle_make_to_vehicle_info(self, vehicle_info_array: list[VehicleInfo],
                                                 llm_corrected_models: list[dict]) -> list[VehicleInfo]:
        for vehicle_info, actual_model in zip(vehicle_info_array, llm_corrected_models):
            vehicle_info.actual_model = actual_model["actual_model"]
        return vehicle_info_array
