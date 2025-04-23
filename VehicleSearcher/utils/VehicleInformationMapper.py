import json

from VehicleSearcher.utils.VehicleInfo import VehicleInfo

#TODO make this a module or a static
class VehicleInformationMapper:
    def deserializeAndMapToVehicleInfo(self, serialized_vehicle_info_from_llm: str) -> list[VehicleInfo]:
        deserialized_vehicle_info: list[dict] = json.loads(serialized_vehicle_info_from_llm)
        return [VehicleInfo(**vehicle) for vehicle in deserialized_vehicle_info]
