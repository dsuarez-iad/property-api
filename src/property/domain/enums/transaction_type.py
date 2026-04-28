from enum import Enum


class TransactionType(str, Enum):
    SALE = "sale"
    RENTAL = "rental"
