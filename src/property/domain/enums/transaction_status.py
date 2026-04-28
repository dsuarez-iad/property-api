from enum import Enum


class TransactionStatus(str, Enum):
    CREATED = "created"
    UNDER_AGREEMENT_VALIDATED = "under_agreement_validated"
    PAID = "paid"
    CANCELED = "canceled"
