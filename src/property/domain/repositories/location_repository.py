from abc import ABC, abstractmethod
from typing import Optional

from ..entities.property_location import PropertyLocation
from ..value_objects.property_id import PropertyId


class LocationRepository(ABC):
    @abstractmethod
    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyLocation]: ...

    @abstractmethod
    def save(self, location: PropertyLocation) -> None: ...
