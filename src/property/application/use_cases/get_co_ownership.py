from dataclasses import dataclass
from typing import Optional

from ...domain.entities.property_co_ownership import PropertyCoOwnership
from ...domain.repositories.co_ownership_repository import CoOwnershipRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class GetCoOwnershipRequest:
    property_id: str


class GetCoOwnership:
    def __init__(self, repo: CoOwnershipRepository) -> None:
        self._repo = repo

    def execute(self, request: GetCoOwnershipRequest) -> Optional[PropertyCoOwnership]:
        return self._repo.get_by_property_id(PropertyId(request.property_id))
