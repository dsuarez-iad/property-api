from dataclasses import dataclass, field
from typing import Optional

from ..exceptions import InvalidEnumValueError
from ..enums.amenities_enums import (
    ComfortFeature,
    HeatingDistribution,
    HeatingPowerSupply,
    HeatingSystem,
    SecurityFeature,
)
from ..value_objects.property_id import PropertyId


def _assert_enum_values(field_name: str, values: list, enum_class) -> None:
    valid = {e.value for e in enum_class}
    for v in values:
        if v not in valid:
            raise InvalidEnumValueError(field_name, v)


@dataclass
class PropertyAmenities:
    property_id: PropertyId
    residence: Optional[bool] = None
    closed_residence: Optional[bool] = None
    security: list = field(default_factory=list)
    heating_system: list = field(default_factory=list)
    heating_distribution: list = field(default_factory=list)
    heating_power_supply: list = field(default_factory=list)
    comfort: list = field(default_factory=list)

    def __post_init__(self) -> None:
        self._validate()

    def _validate(self) -> None:
        _assert_enum_values("security", self.security, SecurityFeature)
        _assert_enum_values("heating_system", self.heating_system, HeatingSystem)
        _assert_enum_values("heating_distribution", self.heating_distribution, HeatingDistribution)
        _assert_enum_values("heating_power_supply", self.heating_power_supply, HeatingPowerSupply)
        _assert_enum_values("comfort", self.comfort, ComfortFeature)

    @classmethod
    def create(cls, property_id: PropertyId, **kwargs) -> "PropertyAmenities":
        return cls(property_id=property_id, **kwargs)

    def change(self, **kwargs) -> None:
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._validate()
