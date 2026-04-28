from abc import ABC, abstractmethod
from typing import Optional

from ..entities.property_overall_information import PropertyOverallInformation
from ..value_objects.property_id import PropertyId


class OverallInformationRepository(ABC):
    @abstractmethod
    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyOverallInformation]: ...

    @abstractmethod
    def save(self, info: PropertyOverallInformation) -> None: ...
