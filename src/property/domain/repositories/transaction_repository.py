from abc import ABC, abstractmethod
from typing import Optional

from ..entities.transaction import Transaction
from ..value_objects.property_id import PropertyId
from ..value_objects.transaction_id import TransactionId


class TransactionRepository(ABC):
    @abstractmethod
    def get_by_id(self, transaction_id: TransactionId) -> Optional[Transaction]: ...

    @abstractmethod
    def get_active_by_property(self, property_id: PropertyId) -> Optional[Transaction]: ...

    @abstractmethod
    def save(self, transaction: Transaction) -> None: ...

    @abstractmethod
    def update(self, transaction: Transaction) -> None: ...
