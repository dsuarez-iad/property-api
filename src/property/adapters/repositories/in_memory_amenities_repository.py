from typing import Optional

from ...domain.entities.property_amenities import PropertyAmenities
from ...domain.repositories.amenities_repository import AmenitiesRepository
from ...domain.value_objects.property_id import PropertyId


class InMemoryAmenitiesRepository(AmenitiesRepository):
    def __init__(self) -> None:
        self._store: dict[str, PropertyAmenities] = {}

    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyAmenities]:
        return self._store.get(str(property_id))

    def save(self, amenities: PropertyAmenities) -> None:
        self._store[str(amenities.property_id)] = amenities
