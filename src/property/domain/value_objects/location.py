from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Location:
    street_name: str
    postal_code: str
    city: str
    country: str
    street_number: Optional[str] = None
    state: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
