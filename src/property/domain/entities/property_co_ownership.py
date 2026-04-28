from dataclasses import dataclass
from typing import Optional

from ..enums.co_ownership_enums import CoOwnershipFrequency
from ..value_objects.property_id import PropertyId


@dataclass
class PropertyCoOwnership:
    property_id: PropertyId
    has_co_ownership: Optional[bool] = None
    lots_reference: Optional[list] = None
    proceeding_underway: Optional[bool] = None
    fees: Optional[float] = None
    frequency: Optional[str] = None
    number_of_main_lots: Optional[int] = None
    number_of_other_lots: Optional[int] = None
    total_number_of_main_lots: Optional[int] = None
    total_number_of_other_lots: Optional[int] = None

    def __post_init__(self) -> None:
        self._validate()

    def _validate(self) -> None:
        if self.has_co_ownership is not True and self._has_attributes():
            raise ValueError("CoOwnership attributes must be null when hasCoOwnership is not true.")
        if self.frequency is not None:
            valid = {e.value for e in CoOwnershipFrequency}
            if self.frequency not in valid:
                raise ValueError(f"Invalid co-ownership frequency '{self.frequency}'.")

    def _has_attributes(self) -> bool:
        return any(v is not None for v in [
            self.lots_reference, self.proceeding_underway, self.fees,
            self.frequency, self.number_of_main_lots, self.number_of_other_lots,
            self.total_number_of_main_lots, self.total_number_of_other_lots,
        ])

    @classmethod
    def create(cls, property_id: PropertyId, **kwargs) -> "PropertyCoOwnership":
        return cls(property_id=property_id, **kwargs)

    def change(self, **kwargs) -> None:
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._validate()
