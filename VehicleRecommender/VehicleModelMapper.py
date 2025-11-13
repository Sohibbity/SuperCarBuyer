from opensearchpy import OpenSearch
from opensearchpy.helpers import field

from ClientFactory import ClientFactory
from Models.VehicleInfo import VehicleInfo
from VehicleRecommender.VehicleSearchQueryBuilder import VehicleSearchQueryBuilder


class VehicleModelMapper:
    def __init__(self, client_factory: ClientFactory):
        self.client_factory = client_factory

    # TODO: Eventually - should be using copies to enforce immutability
    def map_llm_suggested_model_to_canonical_model(self, vehicle_info: VehicleInfo) -> VehicleInfo:
        result = self._retrieve_canonical_model(vehicle_info)
        vehicle_info.canonical_vehicle_model = result
        return vehicle_info

    def _retrieve_canonical_model(self, vehicle_info: VehicleInfo):
        return self._extract_canonical_model_from_open_search_result(self.client_factory.open_search_client.search(
            index="vehicle_catalog_index",
            body=(VehicleSearchQueryBuilder.build_model_match_query(vehicle_info))
        ))

    def _extract_canonical_model_from_open_search_result(self, open_search_result: dict) -> str:
        return open_search_result['hits']['hits'][0]['_source']['model'] if open_search_result['hits']['hits'] else ''


