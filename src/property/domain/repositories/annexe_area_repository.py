from abc import ABC, abstractmethod
from typing import Optional

from ..entities.property_annexe_area import PropertyAnnexeArea
from ..value_objects.annexe_area_id import AnnexeAreaId
from ..value_objects.property_id import PropertyId


class AnnexeAreaRepository(ABC):
    @abstractmethod
    def get(self, annexe_area_id: AnnexeAreaId) -> Optional[PropertyAnnexeArea]: ...

    @abstractmethod
    def list_by_property_id(self, property_id: PropertyId) -> list[PropertyAnnexeArea]: ...

    @abstractmethod
    def save(self, annexe_area: PropertyAnnexeArea) -> None: ...
