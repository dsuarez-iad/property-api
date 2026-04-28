from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Optional

from ..enums.transaction_status import TransactionStatus
from ..exceptions import InvalidStatusTransitionError
from ..value_objects.property_id import PropertyId
from ..value_objects.transaction_id import TransactionId


@dataclass
class Transaction:
    transaction_id: TransactionId
    property_id: PropertyId
    sale_price: Decimal
    status: TransactionStatus
    created_date: datetime
    last_changed_date: datetime
    paid_date: Optional[datetime] = None
    canceled_date: Optional[datetime] = None
    previous_status: Optional[TransactionStatus] = None
    previous_sale_price: Optional[Decimal] = None

    @classmethod
    def create(cls, property_id: PropertyId, sale_price: Decimal) -> "Transaction":
        now = datetime.now()
        return cls(
            transaction_id=TransactionId.generate(),
            property_id=property_id,
            sale_price=sale_price,
            status=TransactionStatus.CREATED,
            created_date=now,
            last_changed_date=now,
        )

    def mark_as_under_agreement_validated(self) -> None:
        self._assert_status(TransactionStatus.CREATED, target=TransactionStatus.UNDER_AGREEMENT_VALIDATED)
        self.previous_status = self.status
        self.status = TransactionStatus.UNDER_AGREEMENT_VALIDATED
        self.last_changed_date = datetime.now()

    def mark_as_paid(self) -> None:
        self._assert_status(
            TransactionStatus.UNDER_AGREEMENT_VALIDATED, target=TransactionStatus.PAID
        )
        self.previous_status = self.status
        self.status = TransactionStatus.PAID
        self.paid_date = datetime.now()
        self.last_changed_date = datetime.now()

    def mark_as_canceled(self) -> None:
        if self.status not in (TransactionStatus.CREATED, TransactionStatus.UNDER_AGREEMENT_VALIDATED):
            raise InvalidStatusTransitionError(self.status.value, TransactionStatus.CANCELED.value)
        self.previous_status = self.status
        self.status = TransactionStatus.CANCELED
        self.canceled_date = datetime.now()
        self.last_changed_date = datetime.now()

    def change_price(self, new_price: Decimal) -> None:
        self.previous_sale_price = self.sale_price
        self.sale_price = new_price
        self.last_changed_date = datetime.now()

    def _assert_status(self, expected: TransactionStatus, target: TransactionStatus) -> None:
        if self.status != expected:
            raise InvalidStatusTransitionError(self.status.value, target.value)
