from typing import Optional

from ...domain.entities.transaction import Transaction
from ...domain.enums.transaction_status import TransactionStatus
from ...domain.repositories.transaction_repository import TransactionRepository
from ...domain.value_objects.property_id import PropertyId
from ...domain.value_objects.transaction_id import TransactionId


class InMemoryTransactionRepository(TransactionRepository):
    def __init__(self) -> None:
        self._store: dict[str, Transaction] = {}

    def get_by_id(self, transaction_id: TransactionId) -> Optional[Transaction]:
        return self._store.get(str(transaction_id))

    def get_active_by_property(self, property_id: PropertyId) -> Optional[Transaction]:
        for tx in self._store.values():
            if str(tx.property_id) == str(property_id) and tx.status not in (
                TransactionStatus.CANCELED,
                TransactionStatus.PAID,
            ):
                return tx
        return None

    def save(self, transaction: Transaction) -> None:
        self._store[str(transaction.transaction_id)] = transaction

    def update(self, transaction: Transaction) -> None:
        self._store[str(transaction.transaction_id)] = transaction

    def all(self) -> list[Transaction]:
        return list(self._store.values())
