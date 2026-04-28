from dataclasses import dataclass
from typing import Optional

from ..value_objects.property_id import PropertyId


@dataclass
class PropertyUnifiedNotes:
    property_id: PropertyId
    content: Optional[str] = None

    @classmethod
    def create(cls, property_id: PropertyId, content: Optional[str] = None) -> "PropertyUnifiedNotes":
        return cls(property_id=property_id, content=content)

    def change(self, content: Optional[str]) -> None:
        self.content = content
