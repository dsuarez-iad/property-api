import re
from dataclasses import dataclass, field
from typing import Optional

from ..exceptions import InvalidPostalCodeError
from ..value_objects.property_id import PropertyId

_POSTAL_CODE_PATTERNS: dict[str, re.Pattern] = {
    "FR": re.compile(r"^\d{5}$"),
    "ES": re.compile(r"^(0[1-9]|[1-4]\d|5[0-2])\d{3}$"),
    "PT": re.compile(r"^[1-9]\d{3}-\d{3}$"),
}


def _validate_postal_code(postal_code: str, country_code: str) -> None:
    pattern = _POSTAL_CODE_PATTERNS.get(country_code.upper())
    if pattern and not pattern.match(postal_code):
        raise InvalidPostalCodeError(postal_code, country_code)


@dataclass
class PropertyLocation:
    property_id: PropertyId
    street_name: str
    postal_code: str
    city: str
    country: str
    country_code: str
    street_number: Optional[str] = None
    street_complement: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    state: Optional[str] = None
    locality: Optional[str] = None
    sub_locality: Optional[str] = None
    sub_region: Optional[str] = None
    formatted_address: Optional[str] = None
    origin: Optional[str] = None
    precision: Optional[str] = None
    administrative_areas: list[dict] = field(default_factory=list)

    @classmethod
    def create(
        cls,
        property_id: PropertyId,
        street_name: str,
        postal_code: str,
        city: str,
        country: str,
        country_code: str,
        street_number: Optional[str] = None,
        street_complement: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        state: Optional[str] = None,
        locality: Optional[str] = None,
        sub_locality: Optional[str] = None,
        sub_region: Optional[str] = None,
        formatted_address: Optional[str] = None,
        origin: Optional[str] = None,
        precision: Optional[str] = None,
    ) -> "PropertyLocation":
        _validate_postal_code(postal_code, country_code)
        return cls(
            property_id=property_id,
            street_name=street_name,
            postal_code=postal_code,
            city=city,
            country=country,
            country_code=country_code,
            street_number=street_number,
            street_complement=street_complement,
            latitude=latitude,
            longitude=longitude,
            state=state,
            locality=locality,
            sub_locality=sub_locality,
            sub_region=sub_region,
            formatted_address=formatted_address,
            origin=origin,
            precision=precision,
        )

    def change(
        self,
        street_name: str,
        postal_code: str,
        city: str,
        country: str,
        country_code: str,
        street_number: Optional[str] = None,
        street_complement: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        state: Optional[str] = None,
        locality: Optional[str] = None,
        sub_locality: Optional[str] = None,
        sub_region: Optional[str] = None,
        formatted_address: Optional[str] = None,
        origin: Optional[str] = None,
        precision: Optional[str] = None,
    ) -> None:
        _validate_postal_code(postal_code, country_code)
        self.street_name = street_name
        self.postal_code = postal_code
        self.city = city
        self.country = country
        self.country_code = country_code
        self.street_number = street_number
        self.street_complement = street_complement
        self.latitude = latitude
        self.longitude = longitude
        self.state = state
        self.locality = locality
        self.sub_locality = sub_locality
        self.sub_region = sub_region
        self.formatted_address = formatted_address
        self.origin = origin
        self.precision = precision
