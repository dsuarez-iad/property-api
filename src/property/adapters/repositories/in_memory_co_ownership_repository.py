from typing import Optional

from ...domain.entities.property_co_ownership import PropertyCoOwnership
from ...domain.repositories.co_ownership_repository import CoOwnershipRepository
from ...domain.value_objects.property_id import PropertyId


class InMemoryCoOwnershipRepository(CoOwnershipRepository):
    def __init__(self) -> None:
        self._store: dict[str, PropertyCoOwnership] = {}

    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyCoOwnership]:
        return self._store.get(str(property_id))

    def save(self, co_ownership: PropertyCoOwnership) -> None:
        self._store[str(co_ownership.property_id)] = co_ownership
