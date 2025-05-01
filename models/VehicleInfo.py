import json
from typing import Optional

from pydantic import BaseModel


# Pydantic model representing structured LLM vehicle recommendation output.
#
# Built on Pydantic to reduce boilerplate (automatic type safety, runtime validation, syntactic sugar),
# while supporting future extension as additional fields are needed.
#
# This class acts as the single source of truth for parsing LLM responses into usable Python objects.
#
# Important:
# - Adding new fields to this class is non-breaking: the response schema will automatically update and enforce the new fields at inference time.
# - HOWEVER, the LLM prompt must also be updated to instruct the model to populate any newly added fields correctly.
#   Otherwise, the LLM will not know about the new fields, and they will be missing or invalid at inference.
# - Parsed data is ALWAYS stored into this class before being passed to downstream APIs.
# - The response schema passed to the LLM (via response_format enforcement) is directly coupled to this model.

class VehicleInfo(BaseModel):
    make: str
    llm_suggested_model: str
    estimated_price: float
    # Todo() Description should NOT be included at the initial search since models are subject to change after the mapper call
    description: str
    actual_model: Optional[str] = None

    class Config:
        frozen = False  # Makes it immutable (like @dataclass(frozen=True)) set to false until we introduce threading & deep copies
        strict = True  # Enforces strict types (no automatic int-to-str coercions)
        validate_assignment = True  # Enforces type checking even after object creation (i.e. when adding additional fields)

    @classmethod
    def response_schema(cls) -> dict:
        return {
            "type": "json_schema",
            "json_schema": {
                "name": "vehicle_recommendations",
                "description": "Structured array of vehicle recommendation objects.",
                "schema": {
                    "type": "array",
                    "items": cls.model_json_schema()
                },
                "strict": True
            }
        }
    @staticmethod
    def deserialize_and_map_to_vehicle_info(serialized_vehicle_info_list: str) -> list["VehicleInfo"]:
        """
        Deserialize a JSON array string returned by the LLM
        into a list of VehicleInfo objects.
        """
        deserialized_vehicle_info: list[dict] = json.loads(serialized_vehicle_info_list)
        return [VehicleInfo(**vehicle) for vehicle in deserialized_vehicle_info]
