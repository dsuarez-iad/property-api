from dataclasses import dataclass

from ...domain.entities.property_annexe_area import PropertyAnnexeArea
from ...domain.repositories.annexe_area_repository import AnnexeAreaRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class ListAnnexeAreasRequest:
    property_id: str


class ListAnnexeAreas:
    def __init__(self, repo: AnnexeAreaRepository) -> None:
        self._repo = repo

    def execute(self, request: ListAnnexeAreasRequest) -> list[PropertyAnnexeArea]:
        return self._repo.list_by_property_id(PropertyId(request.property_id))
