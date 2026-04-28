from typing import Optional

from ...domain.entities.property_surface import PropertySurface
from ...domain.repositories.surface_repository import SurfaceRepository
from ...domain.value_objects.property_id import PropertyId


class InMemorySurfaceRepository(SurfaceRepository):
    def __init__(self) -> None:
        self._store: dict[str, PropertySurface] = {}

    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertySurface]:
        return self._store.get(str(property_id))

    def save(self, surface: PropertySurface) -> None:
        self._store[str(surface.property_id)] = surface
