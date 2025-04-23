import json

from VehicleSearcher.LlmClientWrapper import LlmClientWrapper
from VehicleSearcher.MarketCheckApiClient import MarketCheckApiClient
from VehicleSearcher.VehicleModelMapper import VehicleModelMapper
from VehicleSearcher.VehicleSuggester import VehicleSuggester
from VehicleSearcher.config.constants import DBRX_INSTRUCT_MODEL_NAME, DBRX_LLAMA_MODEL_NAME
from VehicleSearcher.utils import VehicleInfo
from VehicleSearcher.utils.VehicleInformationMapper import VehicleInformationMapper

dbrx_llm_client_wrapper = LlmClientWrapper(endpoint_api_key="dapi09a5bbb3b4d82fc5a4edf3762b3c720f",
                                           llm_endpoint="https://dbc-4378358a-cc34.cloud.databricks.com/serving-endpoints",
                                           model_name=DBRX_INSTRUCT_MODEL_NAME)


vehicle_suggester_test = VehicleSuggester(llm_client_wrapper=dbrx_llm_client_wrapper)

llama_llm_client_wrapper = LlmClientWrapper(endpoint_api_key="dapi09a5bbb3b4d82fc5a4edf3762b3c720f",
                                           llm_endpoint="https://dbc-4378358a-cc34.cloud.databricks.com/serving-endpoints",
                                           model_name=DBRX_LLAMA_MODEL_NAME)





response = vehicle_suggester_test.call_llm_for_vehicle_recommendations()
print(response)

vehicle_info_mapper = VehicleInformationMapper()

vehicle_info_objects: list[VehicleInfo] = vehicle_info_mapper.deserializeAndMapToVehicleInfo(response)
print(vehicle_info_objects)

print("BEGINNING THE MAPPER LOGIC")
market_check_client = MarketCheckApiClient(endpoint="https://mc-api.marketcheck.com/v2/search/car/auto-complete")

mapper = VehicleModelMapper(llm_client_wrapper=llama_llm_client_wrapper, market_check_api_client=market_check_client)
mapped_models = mapper.map_llm_suggested_vehicle_model_to_actual_vehicle_model(raw_vehicle_info=vehicle_info_objects)
print("final updated mapped models here:" f"{mapped_models}")