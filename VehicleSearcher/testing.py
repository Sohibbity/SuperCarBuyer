import json

from VehicleSearcher.VehicleSuggester import VehicleSuggester
from VehicleSearcher.VehicleModelMapper import VehicleTrimMapper
from VehicleSearcher.config.constants import DBRX_INSTRUCT_MODEL_NAME
from VehicleSearcher.utils.VehicleInformationDeserializer import VehicleInformationDeserializer

vehicle_suggester_test = VehicleSuggester(
    endpoint_api_key="dapi09a5bbb3b4d82fc5a4edf3762b3c720f",
    llm_endpoint="https://dbc-4378358a-cc34.cloud.databricks.com/serving-endpoints",
    model_name= DBRX_INSTRUCT_MODEL_NAME
)

response = vehicle_suggester_test.call_llm_for_vehicle_recommendations()
print(response)

vehicle_info_deserializer = VehicleInformationDeserializer()

parsed_response = json.loads(response)
print("parsed_response:" f"{parsed_response}")
vehicle_info_objects = vehicle_info_deserializer.deserializeVehicleInformationArray(parsed_response)
print(vehicle_info_objects)

print("BEGINNING THE MAPPER LOGIC")
mapper = VehicleTrimMapper()
first_vehicle_corrected_model = mapper.map_correct_vehicle_models(vehicle_info_objects)
print("first vehicle:" f"[{first_vehicle_corrected_model}]")
