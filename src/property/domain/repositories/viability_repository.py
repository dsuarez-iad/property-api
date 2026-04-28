from abc import ABC, abstractmethod
from typing import Optional

from ..entities.property_viability import PropertyViability
from ..value_objects.property_id import PropertyId


class ViabilityRepository(ABC):
    @abstractmethod
    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyViability]: ...

    @abstractmethod
    def save(self, viability: PropertyViability) -> None: ...
