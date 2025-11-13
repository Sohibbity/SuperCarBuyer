from Config.Constants import TOP_MATCH_ONLY
from Models import VehicleInfo


class VehicleSearchQueryBuilder:
    """
    Builds fuzzy match queries to map LLM-suggested models to canonical vehicle models.

    Note: Currently passing full VehicleInfo object. As the model grows, consider
    refactoring to pass only (make, llm_suggested_model) instead of entire object.
    Keeping it simple for now.

    Why static methods instead of module-level functions?
    Groups all search query builders in one place. As we add more query types
    (trim level searches, color filters, etc.), they'll all live here under
    VehicleSearchQueryBuilder instead of scattered across the module.
    """
    @staticmethod
    def build_model_match_query(vehicle_info: VehicleInfo):
        query_body = {
            "query": {
                "bool": {
                    "must": [
                        # Filter 1: Exact match on make
                        {
                            "term": {
                                "make": vehicle_info.make # Exact: "Ford"
                            }
                        },
                        # Filter 2: Fuzzy match on models
                        {
                            "match": {
                                "model": {
                                    "query": vehicle_info.llm_suggested_model,  # "f-150 tough"
                                    "fuzziness": "AUTO"
                                }
                            }
                        }
                    ]
                }
            },
            "size": TOP_MATCH_ONLY
        }
        return query_body