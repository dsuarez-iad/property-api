from abc import ABC, abstractmethod
from typing import Optional

from ..entities.property import Property
from ..value_objects.property_id import PropertyId


class PropertyRepository(ABC):
    @abstractmethod
    def get(self, property_id: PropertyId) -> Optional[Property]: ...

    @abstractmethod
    def get_including_deleted(self, property_id: PropertyId) -> Optional[Property]: ...

    @abstractmethod
    def save(self, prop: Property) -> None: ...

    @abstractmethod
    def update(self, prop: Property) -> None: ...
