from VehicleRecommender.LlmClientWrapper import LlmClientWrapper
from VehicleDataProvider.MarketCheckClient import MarketCheckClient
from VehicleRecommender.VehicleModelMapper import VehicleModelMapper
from VehicleRecommender.VehicleSuggester import VehicleSuggester
from VehicleRecommender.config.constants import DBRX_INSTRUCT_MODEL_NAME, DBRX_LLAMA_MODEL_NAME
from VehicleSearcher.VehicleListingRetriever import VehicleListingRetriever
from models import VehicleInfo
from models.testParser import TestParser

# DBRX INSTRUCT HAS BEEN DEPRECATED
# TEMP JUST SWAPPING TO LLAMA
# dbrx_llm_client_wrapper = LlmClientWrapper(endpoint_api_key="dapi09a5bbb3b4d82fc5a4edf3762b3c720f",
#                                            llm_endpoint="https://dbc-4378358a-cc34.cloud.databricks.com/serving-endpoints",
#                                            model_name=DBRX_INSTRUCT_MODEL_NAME)
llama_llm_client_wrapper = LlmClientWrapper(endpoint_api_key="dapic3cbe602cf38de649819cea98aebb6bc",
                                            llm_endpoint="https://dbc-4378358a-cc34.cloud.databricks.com/serving-endpoints",
                                            model_name=DBRX_LLAMA_MODEL_NAME)

vehicle_suggester = VehicleSuggester(llm_client_wrapper=llama_llm_client_wrapper)

market_check_client = MarketCheckClient()

vehicle_model_mapper = VehicleModelMapper(llm_client_wrapper=llama_llm_client_wrapper,
                                          market_check_client=market_check_client)

raw_llm_vehicle_recommendations: str = vehicle_suggester.call_llm_for_vehicle_recommendations()
print("raw response from llm:" f"{raw_llm_vehicle_recommendations}")

# TODO() fix the vehicleinfo.vehicleinfo
vehicle_info_list: list[VehicleInfo] = VehicleInfo.VehicleInfo.deserialize_and_map_to_vehicle_info(
    raw_llm_vehicle_recommendations)

mapped_models: [VehicleInfo] = vehicle_model_mapper.map_llm_suggested_vehicle_model_to_actual_vehicle_model(
    raw_vehicle_info=vehicle_info_list)
print("final mapped models here, ready to execute a search:" f"{mapped_models}")

vehicle_listing_retriever = VehicleListingRetriever(market_check_client=market_check_client)
print("Beggin using the retriever to retrieve valid search listings")
dict_of_all_suggested_vehicles = {
    (mapped_model.make, mapped_model.actual_model): vehicle_listing_retriever.retrieve_vehicle_search_listings(
        mapped_model)
    for mapped_model in mapped_models
}

print(dict_of_all_suggested_vehicles)
test_parser = TestParser()

# print("Retrieving the first element for testing")
# first_element = dict_of_all_suggested_vehicles[('Dodge', 'Charger')]["listings"][0]
# print(first_element)
# print("Converting to data class")
# data_class = test_parser.map_raw_listing_to_vehicle(first_element)
# print(data_class)
# print("type check:" f" [{type(data_class).__name__}]")
# print("----------------------------------")
# print("heres the json of the data class")
# print(data_class.model_dump_json())
array_of_results = test_parser.flatten_all_marketcheck_results(dict_of_all_suggested_vehicles)
