from dataclasses import dataclass
from typing import Optional

from .._merge import merge
from ...domain.entities.property_unified_notes import PropertyUnifiedNotes
from ...domain.exceptions import UnifiedNotesNotFoundError
from ...domain.repositories.unified_notes_repository import UnifiedNotesRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class UpdateUnifiedNotesRequest:
    property_id: str
    content: Optional[str] = None
    allow_create: bool = True


class UpdateUnifiedNotes:
    def __init__(self, repo: UnifiedNotesRepository) -> None:
        self._repo = repo

    def execute(self, request: UpdateUnifiedNotesRequest) -> PropertyUnifiedNotes:
        pid = PropertyId(request.property_id)
        existing = self._repo.get_by_property_id(pid)

        if existing is None:
            if not request.allow_create:
                raise UnifiedNotesNotFoundError(request.property_id)
            notes = PropertyUnifiedNotes.create(property_id=pid, content=request.content)
        else:
            existing.change(content=merge(request.content, existing.content, is_replace=request.allow_create))
            notes = existing

        self._repo.save(notes)
        return notes
