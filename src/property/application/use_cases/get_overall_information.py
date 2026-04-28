from dataclasses import dataclass
from typing import Optional

from ...domain.entities.property_overall_information import PropertyOverallInformation
from ...domain.repositories.overall_information_repository import OverallInformationRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class GetOverallInformationRequest:
    property_id: str


class GetOverallInformation:
    def __init__(self, repo: OverallInformationRepository) -> None:
        self._repo = repo

    def execute(self, request: GetOverallInformationRequest) -> Optional[PropertyOverallInformation]:
        return self._repo.get_by_property_id(PropertyId(request.property_id))
