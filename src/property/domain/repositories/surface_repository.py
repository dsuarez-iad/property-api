from abc import ABC, abstractmethod
from typing import Optional

from ..entities.property_surface import PropertySurface
from ..value_objects.property_id import PropertyId


class SurfaceRepository(ABC):
    @abstractmethod
    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertySurface]: ...

    @abstractmethod
    def save(self, surface: PropertySurface) -> None: ...
