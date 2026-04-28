from dataclasses import dataclass
from decimal import Decimal

from ...domain.entities.transaction import Transaction
from ...domain.exceptions import PropertyNotFoundError
from ...domain.repositories.property_repository import PropertyRepository
from ...domain.repositories.transaction_repository import TransactionRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class MarkPropertyAsOnPromiseRequest:
    property_id: str
    sale_price: Decimal


@dataclass
class MarkPropertyAsOnPromiseResponse:
    property_id: str
    status: str
    transaction_id: str
    sale_price: Decimal


class MarkPropertyAsOnPromise:
    def __init__(
        self,
        property_repository: PropertyRepository,
        transaction_repository: TransactionRepository,
    ) -> None:
        self._property_repository = property_repository
        self._transaction_repository = transaction_repository

    def execute(self, request: MarkPropertyAsOnPromiseRequest) -> MarkPropertyAsOnPromiseResponse:
        property_id = PropertyId(request.property_id)
        prop = self._property_repository.get(property_id)
        if prop is None:
            raise PropertyNotFoundError(request.property_id)

        prop.mark_as_on_promise()

        transaction = Transaction.create(property_id=property_id, sale_price=request.sale_price)
        prop.attach_transaction(transaction.transaction_id)

        self._property_repository.update(prop)
        self._transaction_repository.save(transaction)

        return MarkPropertyAsOnPromiseResponse(
            property_id=str(prop.property_id),
            status=prop.status.value,
            transaction_id=str(transaction.transaction_id),
            sale_price=transaction.sale_price,
        )
