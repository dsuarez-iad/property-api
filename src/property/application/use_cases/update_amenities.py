from dataclasses import dataclass
from typing import Optional

from .._merge import merge, merge_list
from ...domain.entities.property_amenities import PropertyAmenities
from ...domain.exceptions import AmenitiesNotFoundError
from ...domain.repositories.amenities_repository import AmenitiesRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class UpdateAmenitiesRequest:
    property_id: str
    residence: Optional[bool] = None
    closed_residence: Optional[bool] = None
    security: Optional[list] = None
    heating_system: Optional[list] = None
    heating_distribution: Optional[list] = None
    heating_power_supply: Optional[list] = None
    comfort: Optional[list] = None
    allow_create: bool = True


class UpdateAmenities:
    def __init__(self, repo: AmenitiesRepository) -> None:
        self._repo = repo

    def execute(self, request: UpdateAmenitiesRequest) -> PropertyAmenities:
        pid = PropertyId(request.property_id)
        existing = self._repo.get_by_property_id(pid)

        if existing is None:
            if not request.allow_create:
                raise AmenitiesNotFoundError(request.property_id)
            amenities = PropertyAmenities.create(
                property_id=pid,
                residence=request.residence,
                closed_residence=request.closed_residence,
                security=request.security or [],
                heating_system=request.heating_system or [],
                heating_distribution=request.heating_distribution or [],
                heating_power_supply=request.heating_power_supply or [],
                comfort=request.comfort or [],
            )
        else:
            is_replace = request.allow_create
            existing.change(
                residence=merge(request.residence, existing.residence, is_replace=is_replace),
                closed_residence=merge(request.closed_residence, existing.closed_residence, is_replace=is_replace),
                security=merge_list(request.security, existing.security, is_replace=is_replace),
                heating_system=merge_list(request.heating_system, existing.heating_system, is_replace=is_replace),
                heating_distribution=merge_list(request.heating_distribution, existing.heating_distribution, is_replace=is_replace),
                heating_power_supply=merge_list(request.heating_power_supply, existing.heating_power_supply, is_replace=is_replace),
                comfort=merge_list(request.comfort, existing.comfort, is_replace=is_replace),
            )
            amenities = existing

        self._repo.save(amenities)
        return amenities
