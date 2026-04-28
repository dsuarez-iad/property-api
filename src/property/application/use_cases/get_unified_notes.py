from dataclasses import dataclass
from typing import Optional

from ...domain.entities.property_unified_notes import PropertyUnifiedNotes
from ...domain.repositories.unified_notes_repository import UnifiedNotesRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class GetUnifiedNotesRequest:
    property_id: str


class GetUnifiedNotes:
    def __init__(self, repo: UnifiedNotesRepository) -> None:
        self._repo = repo

    def execute(self, request: GetUnifiedNotesRequest) -> Optional[PropertyUnifiedNotes]:
        return self._repo.get_by_property_id(PropertyId(request.property_id))
