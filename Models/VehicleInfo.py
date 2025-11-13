import json
import logging
from typing import Optional

from pydantic import BaseModel

"""
VehicleInfo: Structured data model for LLM vehicle recommendations.

This module provides a Pydantic-based model for parsing and validating LLM outputs
into strongly-typed vehicle recommendation objects.

Design Philosophy:
    - Built on Pydantic to reduce boilerplate (automatic type safety, runtime validation)
    - Acts as the single source of truth for parsing LLM responses into usable Python objects
    - Supports future extension as additional fields are needed

Important Notes on Field Extension:
    - When adding new fields to this model, the schema will automatically update 
      and be enforced in the LLM response format
    - HOWEVER, you MUST also update the LLM prompt to account for the new field,
      especially if the field is NOT Optional
    - Parsed data is ALWAYS stored into this class before being passed to downstream APIs
    - The response schema passed to the LLM (via response_format enforcement) is 
      directly coupled to this model
"""
logger = logging.getLogger(__name__)


class VehicleInfo(BaseModel):
    make: str
    llm_suggested_model: str
    estimated_price: float
    # TODO Description should NOT be included at the initial search since vehicle Models are subject to change after the mapper call
    description: str
    canonical_vehicle_model: Optional[str] = None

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
        try:
            deserialized_vehicle_info: list[dict] = json.loads(serialized_vehicle_info_list)
            return [VehicleInfo(**vehicle) for vehicle in deserialized_vehicle_info]
        except Exception as e:
            logger.error(f"❌ Deserialization failed: {e}")
            logger.error(f"🔍 Raw LLM output: '{serialized_vehicle_info_list}'")
            return []
