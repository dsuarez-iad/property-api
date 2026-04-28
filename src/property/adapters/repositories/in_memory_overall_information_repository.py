from typing import Optional

from ...domain.entities.property_overall_information import PropertyOverallInformation
from ...domain.repositories.overall_information_repository import OverallInformationRepository
from ...domain.value_objects.property_id import PropertyId


class InMemoryOverallInformationRepository(OverallInformationRepository):
    def __init__(self) -> None:
        self._store: dict[str, PropertyOverallInformation] = {}

    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyOverallInformation]:
        return self._store.get(str(property_id))

    def save(self, info: PropertyOverallInformation) -> None:
        self._store[str(info.property_id)] = info
