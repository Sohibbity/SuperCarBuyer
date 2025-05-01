from typing import Optional

from pydantic import BaseModel


class BuildInfo(BaseModel):
    year: int
    vehicle_type: str
    transmission: str
    drivetrain: str
    engine: Optional[str] = None
    engine_size: Optional[float] = None
    doors: Optional[int] = None
    cylinders: Optional[int] = None
    made_in: str
    std_seating: Optional[int] = None
    highway_mpg: Optional[int] = None
    city_mpg: Optional[int] = None