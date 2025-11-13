from ClientFactory.ClientFactory import ClientFactory
from Models.VehicleInfo import VehicleInfo
from VehicleRecommender.VehicleModelMapper import VehicleModelMapperWIP
from VehicleRecommender.VehicleSearchQueryBuilder import VehicleSearchQueryBuilder


def main():
    client_factory = ClientFactory()
    vehicle_query_builder = VehicleSearchQueryBuilder()
    new_vehicle_mapper = VehicleModelMapperWIP(client_factory)

    test_vehicle_info = VehicleInfo(
        make = 'Ford',
        llm_suggested_model = '150 super duty',
        estimated_price = 15000,
        description = 'test description'



    )

    result = new_vehicle_mapper.retrieve_canonical_model_from_llm_suggested_model(test_vehicle_info)
    print(result)



if __name__ == "__main__":
    main()