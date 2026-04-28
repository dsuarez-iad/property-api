from typing import Optional

from ...domain.entities.property_location import PropertyLocation
from ...domain.repositories.location_repository import LocationRepository
from ...domain.value_objects.property_id import PropertyId


class InMemoryLocationRepository(LocationRepository):
    def __init__(self) -> None:
        self._store: dict[str, PropertyLocation] = {}

    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyLocation]:
        return self._store.get(str(property_id))

    def save(self, location: PropertyLocation) -> None:
        self._store[str(location.property_id)] = location

    def all(self) -> list[PropertyLocation]:
        return list(self._store.values())
