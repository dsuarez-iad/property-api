from dataclasses import dataclass

from ...domain.exceptions import PropertyNotFoundError, TransactionNotFoundError
from ...domain.repositories.property_repository import PropertyRepository
from ...domain.repositories.transaction_repository import TransactionRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class MarkPropertyAsSoldRequest:
    property_id: str


@dataclass
class MarkPropertyAsSoldResponse:
    property_id: str
    status: str
    transaction_id: str


class MarkPropertyAsSold:
    def __init__(
        self,
        property_repository: PropertyRepository,
        transaction_repository: TransactionRepository,
    ) -> None:
        self._property_repository = property_repository
        self._transaction_repository = transaction_repository

    def execute(self, request: MarkPropertyAsSoldRequest) -> MarkPropertyAsSoldResponse:
        property_id = PropertyId(request.property_id)
        prop = self._property_repository.get(property_id)
        if prop is None:
            raise PropertyNotFoundError(request.property_id)

        transaction = self._transaction_repository.get_active_by_property(property_id)
        if transaction is None:
            raise TransactionNotFoundError(request.property_id)

        prop.mark_as_sold()
        transaction.mark_as_under_agreement_validated()

        self._property_repository.update(prop)
        self._transaction_repository.update(transaction)

        return MarkPropertyAsSoldResponse(
            property_id=str(prop.property_id),
            status=prop.status.value,
            transaction_id=str(transaction.transaction_id),
        )
