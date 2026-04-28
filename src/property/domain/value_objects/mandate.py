from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID, uuid4


@dataclass(frozen=True)
class MandateId:
    value: UUID

    def __init__(self, value: str | UUID) -> None:
        object.__setattr__(self, "value", UUID(str(value)) if isinstance(value, str) else value)

    @classmethod
    def generate(cls) -> "MandateId":
        return cls(uuid4())

    def __str__(self) -> str:
        return str(self.value)


@dataclass(frozen=True)
class Mandate:
    mandate_id: MandateId
    mandate_number: str
    official_price: Decimal
    created_at: datetime

    @classmethod
    def create(cls, mandate_number: str, official_price: Decimal) -> "Mandate":
        return cls(
            mandate_id=MandateId.generate(),
            mandate_number=mandate_number,
            official_price=official_price,
            created_at=datetime.now(),
        )
