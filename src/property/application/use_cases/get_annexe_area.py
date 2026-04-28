from dataclasses import dataclass

from ...domain.entities.property_annexe_area import PropertyAnnexeArea
from ...domain.exceptions import AnnexeAreaNotFoundError
from ...domain.repositories.annexe_area_repository import AnnexeAreaRepository
from ...domain.value_objects.annexe_area_id import AnnexeAreaId


@dataclass
class GetAnnexeAreaRequest:
    annexe_area_id: str


class GetAnnexeArea:
    def __init__(self, repo: AnnexeAreaRepository) -> None:
        self._repo = repo

    def execute(self, request: GetAnnexeAreaRequest) -> PropertyAnnexeArea:
        area = self._repo.get(AnnexeAreaId(request.annexe_area_id))
        if area is None:
            raise AnnexeAreaNotFoundError(request.annexe_area_id)
        return area
