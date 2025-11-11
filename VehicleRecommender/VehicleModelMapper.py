import json
import logging

from Enums.Enums import LLMMessageRole
from VehicleDataProvider.MarketCheckClient import MarketCheckClient
from VehicleRecommender import LlmClientWrapper
from VehicleRecommender.Config.PromptConstants import VEHICLE_MAPPER_PROMPT_PATH
from Models import VehicleInfo
from Utils.Helpers import load_prompt, llm_retry_on_parse_error

logger = logging.getLogger(__name__)

class VehicleModelMapper:
    """
    VehicleModelMapper: Normalizes LLM-suggested vehicle models against actual inventory.

    This class prevents LLM hallucinations by validating suggested models against
    MarketCheck's vehicle registry. For example, if the LLM suggests "Mazda CX-5",
    this mapper standardizes it to the actual available model like "Mazda CX-5 AWD".

    Current Implementation:
        Proof-of-concept that calls MarketCheck API in real-time for each search.

    # TODO:
    Future Implementation:
        Should be refactored as an offline ETL job that:
        - Periodically syncs all make/model combinations from MarketCheck vehicle registry
        - Creates a searchable index of canonical model names
        - Eliminates per-request API calls and improves latency
        - Allows fuzzy matching for better LLM model suggestions
    """

    # JSON schema for LLM structured output enforcement
    MAPPED_MODEL_RESPONSE_FORMAT = {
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

    def __init__(self, llm_client_wrapper: LlmClientWrapper, market_check_client: MarketCheckClient):
        self.llm_client_wrapper = llm_client_wrapper
        self.market_check_client = market_check_client
        self.mapper_prompt = load_prompt(VEHICLE_MAPPER_PROMPT_PATH)

    def map_llm_suggested_vehicle_model_to_canonical_vehicle_model(self, raw_vehicle_info: list[VehicleInfo]) -> list[
        VehicleInfo]:
        """
           Map LLM-suggested models to canonical MarketCheck inventory models.

           Args:
               raw_vehicle_info: List of VehicleInfo with unvalidated llm_suggested_model

           Returns:
               List of VehicleInfo with actual_model field populated from API
           """
        available_models = self._retrieve_canonical_vehicle_models(raw_vehicle_info)
        if len(raw_vehicle_info) != len(available_models):
            logger.error(
                f"List length mismatch: {len(raw_vehicle_info)} vehicles vs {len(available_models)} model responses")
            return []
        llm_corrected_models = self._call_llm_for_canonical_models(raw_vehicle_info, available_models)
        formatted_corrected_models = [json.loads(raw_model) for raw_model in llm_corrected_models]
        vehicle_info_with_actual_model = self._update_vehicle_info_with_canonical_model_info(raw_vehicle_info,
                                                                                             formatted_corrected_models)

        return vehicle_info_with_actual_model

    def _retrieve_canonical_vehicle_models(self, raw_vehicle_info: list[VehicleInfo]) -> list[dict]:
        available_models = self.market_check_client.retrieve_accurate_vehicle_model_information(
            vehicle_info_list=raw_vehicle_info)
        return available_models

    @llm_retry_on_parse_error(max_retries=3, return_type = "list")
    def _call_llm_for_canonical_models(self, raw_vehicle_info: list[VehicleInfo],
                                       available_models: list[dict]) -> list[str]:
        corrected_models = []
        for raw_vehicle, actual_models_for_vehicle_make in zip(raw_vehicle_info, available_models):
            try:
                response = self.llm_client_wrapper.client.chat.completions.create(
                    model=self.llm_client_wrapper.model_name,
                    messages=[
                        {
                            "role": LLMMessageRole.SYSTEM.value,
                            "content": self.mapper_prompt,
                        },
                        {
                            "role": LLMMessageRole.USER.value,
                            "content": f"Available vehicle models: [{actual_models_for_vehicle_make['terms']}]",
                        },
                        {
                            "role": LLMMessageRole.USER.value,
                            "content": f"Raw vehicle model: [{raw_vehicle}]",
                        },
                    ],
                    max_tokens=500,
                    response_format=self.MAPPED_MODEL_RESPONSE_FORMAT,
                    stream=False,
                )
                model_chosen = response.choices[0].message.content
                corrected_models.append(model_chosen)

            except Exception as e:
                # TODO: Update more specific exception handling (JSONDecodeError, APIError, etc.)
                corrected_models.append(json.dumps({"actual_model": raw_vehicle.llm_suggested_model}))

        return corrected_models

    def _update_vehicle_info_with_canonical_model_info(self, vehicle_info_array: list[VehicleInfo],
                                                       llm_corrected_models: list[dict]) -> list[VehicleInfo]:
        for vehicle_info, actual_model in zip(vehicle_info_array, llm_corrected_models):
            vehicle_info.actual_model = actual_model["actual_model"]
        return vehicle_info_array
