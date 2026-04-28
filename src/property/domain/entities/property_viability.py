from dataclasses import dataclass, field
from typing import Optional

from ..exceptions import InvalidEnumValueError
from ..enums.viability_enums import ConnectedPlot, ExistingNetwork, ToBeExpected, ToBeRemoved
from ..value_objects.property_id import PropertyId


def _assert_enum_values(field_name: str, values: list, enum_class) -> None:
    valid = {e.value for e in enum_class}
    for v in values:
        if v not in valid:
            raise InvalidEnumValueError(field_name, v)


@dataclass
class PropertyViability:
    property_id: PropertyId
    trucks_access_required: Optional[bool] = None
    to_be_removed: list = field(default_factory=list)
    to_be_expected: list = field(default_factory=list)
    existing_networks: list = field(default_factory=list)
    connected_plot: list = field(default_factory=list)

    def __post_init__(self) -> None:
        self._validate()

    def _validate(self) -> None:
        _assert_enum_values("to_be_removed", self.to_be_removed, ToBeRemoved)
        _assert_enum_values("to_be_expected", self.to_be_expected, ToBeExpected)
        _assert_enum_values("existing_networks", self.existing_networks, ExistingNetwork)
        _assert_enum_values("connected_plot", self.connected_plot, ConnectedPlot)

    @classmethod
    def create(cls, property_id: PropertyId, **kwargs) -> "PropertyViability":
        return cls(property_id=property_id, **kwargs)

    def change(self, **kwargs) -> None:
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._validate()
