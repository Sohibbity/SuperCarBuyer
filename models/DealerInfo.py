from typing import Optional

from pydantic import BaseModel


class DealerInfo(BaseModel):
    website: str
    name: str
    phone: str
    seller_email: Optional[str] = None

