"""
DealerInfo: Dealership contact and location information.

Extracted from MarketCheck API responses to enable test drive scheduling
and customer contact.
"""

from typing import Optional
from pydantic import BaseModel


class DealerInfo(BaseModel):
    """
    Dealership contact information.

    Fields:
        website: Dealership website URL
        name: Dealership name/brand
        phone: Primary contact phone number
        seller_email: Sales email address (optional)
    """

    website: str
    name: str
    phone: str
    seller_email: Optional[str] = None
