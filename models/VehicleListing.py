from typing import List, Optional
from pydantic import BaseModel

from models.BuildInfo import BuildInfo
from models.DealerInfo import DealerInfo


class VehicleListing(BaseModel):
    vin: str
    heading: str
    price: float
    miles: Optional[float] = None
    msrp: Optional[float] = None
    vdp_url: str
    photo_links: List[str]= None
    dealer: DealerInfo
    build: BuildInfo
    dist: Optional[float] = None
