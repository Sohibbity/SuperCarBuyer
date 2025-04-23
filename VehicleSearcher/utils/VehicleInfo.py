from dataclasses import dataclass
from typing import Optional


@dataclass
class VehicleInfo:
    make: str
    llm_suggested_model: str
    estimated_price: float
    description: str
    actual_model: Optional[str] = None
    actual_trim: Optional[str] = None
    # Deprecated 4/23/2025
    suggested_trim_from_llm: Optional[str] = None


