from typing import Optional

from ...domain.entities.property import Property
from ...domain.repositories.property_repository import PropertyRepository
from ...domain.value_objects.property_id import PropertyId


class InMemoryPropertyRepository(PropertyRepository):
    def __init__(self) -> None:
        self._store: dict[str, Property] = {}

    def get(self, property_id: PropertyId) -> Optional[Property]:
        prop = self._store.get(str(property_id))
        if prop is None or prop.deleted_at is not None:
            return None
        return prop

    def get_including_deleted(self, property_id: PropertyId) -> Optional[Property]:
        return self._store.get(str(property_id))

    def save(self, prop: Property) -> None:
        self._store[str(prop.property_id)] = prop

    def update(self, prop: Property) -> None:
        self._store[str(prop.property_id)] = prop

    def all(self) -> list[Property]:
        return list(self._store.values())
