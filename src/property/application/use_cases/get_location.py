from dataclasses import dataclass
from typing import Optional

from ...domain.exceptions import LocationNotFoundError
from ...domain.repositories.location_repository import LocationRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class GetLocationRequest:
    property_id: str


@dataclass
class GetLocationResponse:
    property_id: str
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
    administrative_areas: list = None

    def __post_init__(self) -> None:
        if self.administrative_areas is None:
            self.administrative_areas = []


class GetLocation:
    def __init__(self, location_repository: LocationRepository) -> None:
        self._location_repository = location_repository

    def execute(self, request: GetLocationRequest) -> GetLocationResponse:
        location = self._location_repository.get_by_property_id(PropertyId(request.property_id))
        if location is None:
            raise LocationNotFoundError(request.property_id)

        return GetLocationResponse(
            property_id=str(location.property_id),
            street_name=location.street_name,
            postal_code=location.postal_code,
            city=location.city,
            country=location.country,
            country_code=location.country_code,
            street_number=location.street_number,
            street_complement=location.street_complement,
            latitude=location.latitude,
            longitude=location.longitude,
            state=location.state,
            locality=location.locality,
            sub_locality=location.sub_locality,
            sub_region=location.sub_region,
            formatted_address=location.formatted_address,
            origin=location.origin,
            precision=location.precision,
            administrative_areas=list(location.administrative_areas),
        )
