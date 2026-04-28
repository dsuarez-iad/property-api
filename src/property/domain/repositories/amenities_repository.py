from abc import ABC, abstractmethod
from typing import Optional

from ..entities.property_amenities import PropertyAmenities
from ..value_objects.property_id import PropertyId


class AmenitiesRepository(ABC):
    @abstractmethod
    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyAmenities]: ...

    @abstractmethod
    def save(self, amenities: PropertyAmenities) -> None: ...
