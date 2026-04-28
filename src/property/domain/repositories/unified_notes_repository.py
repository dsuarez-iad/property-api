from abc import ABC, abstractmethod
from typing import Optional

from ..entities.property_unified_notes import PropertyUnifiedNotes
from ..value_objects.property_id import PropertyId


class UnifiedNotesRepository(ABC):
    @abstractmethod
    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyUnifiedNotes]: ...

    @abstractmethod
    def save(self, notes: PropertyUnifiedNotes) -> None: ...
