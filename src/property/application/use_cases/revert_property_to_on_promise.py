from dataclasses import dataclass

from ...domain.exceptions import PropertyNotFoundError, TransactionNotFoundError
from ...domain.repositories.property_repository import PropertyRepository
from ...domain.repositories.transaction_repository import TransactionRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class RevertPropertyToOnPromiseRequest:
    property_id: str


@dataclass
class RevertPropertyToOnPromiseResponse:
    property_id: str
    status: str


class RevertPropertyToOnPromise:
    def __init__(
        self,
        property_repository: PropertyRepository,
        transaction_repository: TransactionRepository,
    ) -> None:
        self._property_repository = property_repository
        self._transaction_repository = transaction_repository

    def execute(self, request: RevertPropertyToOnPromiseRequest) -> RevertPropertyToOnPromiseResponse:
        property_id = PropertyId(request.property_id)
        prop = self._property_repository.get(property_id)
        if prop is None:
            raise PropertyNotFoundError(request.property_id)

        transaction = self._transaction_repository.get_active_by_property(property_id)
        if transaction is None:
            raise TransactionNotFoundError(request.property_id)

        prop.revert_to_on_promise()
        transaction.mark_as_canceled()

        self._property_repository.update(prop)
        self._transaction_repository.update(transaction)

        return RevertPropertyToOnPromiseResponse(
            property_id=str(prop.property_id),
            status=prop.status.value,
        )
