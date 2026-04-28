from dataclasses import dataclass
from typing import Optional

from ...domain.entities.property_amenities import PropertyAmenities
from ...domain.repositories.amenities_repository import AmenitiesRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class GetAmenitiesRequest:
    property_id: str


class GetAmenities:
    def __init__(self, repo: AmenitiesRepository) -> None:
        self._repo = repo

    def execute(self, request: GetAmenitiesRequest) -> Optional[PropertyAmenities]:
        return self._repo.get_by_property_id(PropertyId(request.property_id))
