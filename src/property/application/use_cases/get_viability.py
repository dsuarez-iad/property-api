from dataclasses import dataclass
from typing import Optional

from ...domain.entities.property_viability import PropertyViability
from ...domain.repositories.viability_repository import ViabilityRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class GetViabilityRequest:
    property_id: str


class GetViability:
    def __init__(self, repo: ViabilityRepository) -> None:
        self._repo = repo

    def execute(self, request: GetViabilityRequest) -> Optional[PropertyViability]:
        return self._repo.get_by_property_id(PropertyId(request.property_id))
