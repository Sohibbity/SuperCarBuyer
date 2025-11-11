"""
VehicleListing: Complete vehicle search result with all details.

Combines build specifications, dealer info, and inventory details
into a single data structure for presentation and test drive scheduling.
"""

from typing import List, Optional
from pydantic import BaseModel

from Models.BuildInfo import BuildInfo
from Models.DealerInfo import DealerInfo


class VehicleListing(BaseModel):
    """

    This is the final data model passed to presentation layers.
    Future: Will be extended to support filtering, sorting, and test drive scheduling.

    Represents a single vehicle available for purchase, with all specifications,
    dealer information, and links to inventory/photos.

    #TODO Implement a Transformer for VehicleListing -> Searchable UI Result (See VehiclePresenter.py)

    Fields:
        vin: Vehicle Identification Number (unique identifier)
        heading: Display title (e.g., "2025 Chevrolet Corvette Z06")
        price: Current asking price in USD
        miles: Odometer reading (optional, usually 0-100 for new vehicles)
        msrp: Manufacturer suggested retail price (optional)
        vdp_url: Direct link to vehicle detail page on dealership website
        photo_links: URLs to vehicle photos from inventory
        dealer: DealerInfo object with contact details
        build: BuildInfo object with specifications
        dist: Distance from search origin in miles (optional)
    """

    vin: str
    heading: str
    price: float
    miles: Optional[float] = None
    msrp: Optional[float] = None
    vdp_url: str
    photo_links: List[str] = None
    dealer: DealerInfo
    build: BuildInfo
    dist: Optional[float] = None
