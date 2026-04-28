from dataclasses import dataclass
from typing import Optional

from .._merge import merge
from ...domain.entities.property_location import PropertyLocation
from ...domain.exceptions import InvalidPostalCodeError, LocationNotFoundError
from ...domain.repositories.location_repository import LocationRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class UpdateLocationRequest:
    property_id: str
    street_name: Optional[str] = None
    postal_code: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    country_code: Optional[str] = None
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
    allow_create: bool = True


@dataclass
class UpdateLocationResponse:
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


class UpdateLocation:
    def __init__(self, location_repository: LocationRepository) -> None:
        self._location_repository = location_repository

    def execute(self, request: UpdateLocationRequest) -> UpdateLocationResponse:
        property_id = PropertyId(request.property_id)
        existing = self._location_repository.get_by_property_id(property_id)

        if existing is None and not request.allow_create:
            raise LocationNotFoundError(request.property_id)

        ex = existing
        is_replace = request.allow_create
        street_name = merge(request.street_name, ex.street_name if ex else None, is_replace=is_replace)
        postal_code = merge(request.postal_code, ex.postal_code if ex else None, is_replace=is_replace)
        city = merge(request.city, ex.city if ex else None, is_replace=is_replace)
        country = merge(request.country, ex.country if ex else None, is_replace=is_replace)
        country_code = merge(request.country_code, ex.country_code if ex else None, is_replace=is_replace)

        optional_fields = dict(
            street_number=merge(request.street_number, ex.street_number if ex else None, is_replace=is_replace),
            street_complement=merge(request.street_complement, ex.street_complement if ex else None, is_replace=is_replace),
            latitude=merge(request.latitude, ex.latitude if ex else None, is_replace=is_replace),
            longitude=merge(request.longitude, ex.longitude if ex else None, is_replace=is_replace),
            state=merge(request.state, ex.state if ex else None, is_replace=is_replace),
            locality=merge(request.locality, ex.locality if ex else None, is_replace=is_replace),
            sub_locality=merge(request.sub_locality, ex.sub_locality if ex else None, is_replace=is_replace),
            sub_region=merge(request.sub_region, ex.sub_region if ex else None, is_replace=is_replace),
            formatted_address=merge(request.formatted_address, ex.formatted_address if ex else None, is_replace=is_replace),
            origin=merge(request.origin, ex.origin if ex else None, is_replace=is_replace),
            precision=merge(request.precision, ex.precision if ex else None, is_replace=is_replace),
        )

        if existing is None:
            location = PropertyLocation.create(
                property_id=property_id,
                street_name=street_name,
                postal_code=postal_code,
                city=city,
                country=country,
                country_code=country_code,
                **optional_fields,
            )
        else:
            existing.change(
                street_name=street_name,
                postal_code=postal_code,
                city=city,
                country=country,
                country_code=country_code,
                **optional_fields,
            )
            location = existing

        self._location_repository.save(location)

        return UpdateLocationResponse(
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
