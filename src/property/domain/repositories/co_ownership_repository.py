from abc import ABC, abstractmethod
from typing import Optional

from ..entities.property_co_ownership import PropertyCoOwnership
from ..value_objects.property_id import PropertyId


class CoOwnershipRepository(ABC):
    @abstractmethod
    def get_by_property_id(self, property_id: PropertyId) -> Optional[PropertyCoOwnership]: ...

    @abstractmethod
    def save(self, co_ownership: PropertyCoOwnership) -> None: ...
