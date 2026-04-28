from typing import Optional

from ...domain.entities.property_viability import PropertyViability
from ...domain.repositories.viability_repository import ViabilityRepository
from ...domain.value_objects.property_id import PropertyId


class InMemoryViabilityRepository(ViabilityRepository):
    def __init__(self) -> None:
        self._store: dict[str, PropertyViability] = {}

    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyViability]:
        return self._store.get(str(property_id))

    def save(self, viability: PropertyViability) -> None:
        self._store[str(viability.property_id)] = viability
