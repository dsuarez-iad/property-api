from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass(frozen=True)
class PropertyId:
    value: UUID

    def __init__(self, value: str | UUID) -> None:
        object.__setattr__(self, "value", UUID(str(value)) if isinstance(value, str) else value)

    @classmethod
    def generate(cls) -> "PropertyId":
        return cls(uuid4())

    def __str__(self) -> str:
        return str(self.value)
