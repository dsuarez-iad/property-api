from typing import Optional

from ...domain.entities.property_unified_notes import PropertyUnifiedNotes
from ...domain.repositories.unified_notes_repository import UnifiedNotesRepository
from ...domain.value_objects.property_id import PropertyId


class InMemoryUnifiedNotesRepository(UnifiedNotesRepository):
    def __init__(self) -> None:
        self._store: dict[str, PropertyUnifiedNotes] = {}

    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyUnifiedNotes]:
        return self._store.get(str(property_id))

    def save(self, notes: PropertyUnifiedNotes) -> None:
        self._store[str(notes.property_id)] = notes
