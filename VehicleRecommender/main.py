from VehicleRecommender.LlmClientWrapper import LlmClientWrapper
from VehicleDataProvider.MarketCheckClient import MarketCheckClient
from VehicleRecommender.VehicleModelMapper import VehicleModelMapper
from VehicleRecommender.VehicleSuggester import VehicleSuggester
from VehicleRecommender.config.constants import DBRX_INSTRUCT_MODEL_NAME, DBRX_LLAMA_MODEL_NAME
from VehicleRecommender.models import VehicleInfo

dbrx_llm_client_wrapper = LlmClientWrapper(endpoint_api_key="dapi09a5bbb3b4d82fc5a4edf3762b3c720f",
                                           llm_endpoint="https://dbc-4378358a-cc34.cloud.databricks.com/serving-endpoints",
                                           model_name=DBRX_INSTRUCT_MODEL_NAME)

vehicle_suggester = VehicleSuggester(llm_client_wrapper=dbrx_llm_client_wrapper)

llama_llm_client_wrapper = LlmClientWrapper(endpoint_api_key="dapi09a5bbb3b4d82fc5a4edf3762b3c720f",
                                            llm_endpoint="https://dbc-4378358a-cc34.cloud.databricks.com/serving-endpoints",
                                            model_name=DBRX_LLAMA_MODEL_NAME)

market_check_client = MarketCheckClient()

vehicle_model_mapper = VehicleModelMapper(llm_client_wrapper=llama_llm_client_wrapper,
                                          market_check_client=market_check_client)

raw_llm_vehicle_recommendations: str = vehicle_suggester.call_llm_for_vehicle_recommendations()
print("raw response from llm:" f"{raw_llm_vehicle_recommendations}")

#TODO() fix the vehicleinfo.vehicleinfo
vehicle_info_list: list[VehicleInfo] = VehicleInfo.VehicleInfo.deserialize_and_map_to_vehicle_info(
    raw_llm_vehicle_recommendations)

mapped_models: [VehicleInfo] = vehicle_model_mapper.map_llm_suggested_vehicle_model_to_actual_vehicle_model(
    raw_vehicle_info=vehicle_info_list)
print("final mapped models here, ready to execute a search:" f"{mapped_models}")


print("Beggin using the retriever to retrieve valid search listings")
dict_of_all_suggested_vehicles = {}
for mapped_model in mapped_models:
    key = (mapped_model.make, mapped_model.actual_model)
    retrieving_listings_test = market_check_client.retrieve_vehicle_search_listings(mapped_model)
    dict_of_all_suggested_vehicles[key] = retrieving_listings_test

print(dict_of_all_suggested_vehicles)