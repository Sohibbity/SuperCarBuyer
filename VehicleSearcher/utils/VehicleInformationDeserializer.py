from VehicleSearcher.utils.VehicleInfo import VehicleInfo


class VehicleInformationDeserializer:
    def deserializeVehicleInformationArray(self, json_array_object: list[dict]) -> list[VehicleInfo]:
        return [VehicleInfo(**vehicle) for vehicle in json_array_object]
