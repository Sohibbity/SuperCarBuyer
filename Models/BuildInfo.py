"""
BuildInfo: Vehicle specification and build details.

Represents technical specifications extracted from vehicle API responses.
All fields are optional except year, vehicle_type, transmission, drivetrain, and made_in
to accommodate incomplete API data.
"""

from typing import Optional
from pydantic import BaseModel


class BuildInfo(BaseModel):
    """
    Vehicle specifications and performance characteristics.

    Fields:
        year: Model year (e.g., 2025)
        vehicle_type: Body type (Car, SUV, Truck, Van, etc.)
        transmission: Transmission type (Automatic, Manual, CVT)
        drivetrain: Powertrain configuration (FWD, RWD, AWD, 4WD)
        engine: Engine description (e.g., "5.0L V8")
        engine_size: Displacement in liters (optional)
        doors: Number of doors (optional, varies by configuration)
        cylinders: Number of cylinders (optional)
        made_in: Manufacturing country
        std_seating: Standard seating capacity (optional)
        highway_mpg: Highway fuel efficiency (optional)
        city_mpg: City fuel efficiency (optional)
    """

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
