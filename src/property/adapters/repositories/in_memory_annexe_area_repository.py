from typing import Optional

from ...domain.entities.property_annexe_area import PropertyAnnexeArea
from ...domain.repositories.annexe_area_repository import AnnexeAreaRepository
from ...domain.value_objects.annexe_area_id import AnnexeAreaId
from ...domain.value_objects.property_id import PropertyId


class InMemoryAnnexeAreaRepository(AnnexeAreaRepository):
    def __init__(self) -> None:
        self._store: dict[str, PropertyAnnexeArea] = {}

    def get(self, annexe_area_id: AnnexeAreaId) -> Optional[PropertyAnnexeArea]:
        return self._store.get(str(annexe_area_id))

    def list_by_property_id(self, property_id: PropertyId) -> list[PropertyAnnexeArea]:
        return [a for a in self._store.values() if str(a.property_id) == str(property_id)]

    def save(self, annexe_area: PropertyAnnexeArea) -> None:
        self._store[str(annexe_area.annexe_area_id)] = annexe_area
