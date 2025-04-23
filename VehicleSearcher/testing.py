import json

from VehicleSearcher.VehicleSuggester import VehicleSuggester
from VehicleSearcher.VehicleModelMapper import VehicleModelMapper
from VehicleSearcher.config.constants import DBRX_INSTRUCT_MODEL_NAME
from VehicleSearcher.utils.VehicleInformationDeserializer import VehicleInformationDeserializer

vehicle_suggester_test = VehicleSuggester(
    endpoint_api_key="dapi09a5bbb3b4d82fc5a4edf3762b3c720f",
    llm_endpoint="https://dbc-4378358a-cc34.cloud.databricks.com/serving-endpoints",
    model_name=DBRX_INSTRUCT_MODEL_NAME
)

response = vehicle_suggester_test.call_llm_for_vehicle_recommendations()
print(response)

vehicle_info_deserializer = VehicleInformationDeserializer()

parsed_response = json.loads(response)
print("parsed_response:" f"{parsed_response}")
vehicle_info_objects = vehicle_info_deserializer.deserializeVehicleInformationArray(parsed_response)
print(vehicle_info_objects)

print("BEGINNING THE MAPPER LOGIC")
mapper = VehicleModelMapper()
models_associated_with_first_car = mapper.map_correct_vehicle_models(vehicle_info_objects)
print("first vehicle:" f"[{models_associated_with_first_car}]")
first_vehicle = vehicle_info_objects[0].llm_suggested_model
# ------------------------------- Begin Updating Model Calls -------------------------------
llm_call_returning_updated_info = mapper.call_light_weight_model_to_fix_models(first_vehicle,
                                                                               models_associated_with_first_car)
vehicle_model_with_updated_info_in_class = mapper.update_data_class_with_correct_info(vehicle_info_objects,
                                                                                      llm_call_returning_updated_info)
print("BELOW SHOULD BE THE DATA INFO CLASS WITH THE ACTUAL MODEL INFO PRESENT")
print(vehicle_model_with_updated_info_in_class)
