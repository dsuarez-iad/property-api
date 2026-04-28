from dataclasses import dataclass
from typing import Optional

from ..exceptions import InvalidEnumValueError
from ..enums.overall_information_enums import Exposure
from ..enums.room_enums import (
    RoomEquipment,
    RoomFlooring,
    RoomGlazing,
    RoomOverallCondition,
    RoomSubType,
    RoomType,
)
from ..value_objects.property_id import PropertyId
from ..value_objects.room_id import RoomId


def _assert_enum(field_name: str, value: Optional[str], enum_class) -> None:
    if value is not None:
        valid = {e.value for e in enum_class}
        if value not in valid:
            raise InvalidEnumValueError(field_name, value)


def _assert_enum_list(field_name: str, values: Optional[list], enum_class) -> None:
    valid = {e.value for e in enum_class}
    for v in (values or []):
        if v not in valid:
            raise InvalidEnumValueError(field_name, v)


@dataclass
class PropertyRoom:
    room_id: RoomId
    property_id: PropertyId
    room_type: str
    sub_type: Optional[str] = None
    denomination: str = ""
    surface_area: Optional[float] = None
    description: Optional[str] = None
    exposures: Optional[list] = None
    storey: Optional[int] = None
    equipments: Optional[list] = None
    overall_condition: Optional[str] = None
    flooring: Optional[str] = None
    glazing: Optional[str] = None

    def __post_init__(self) -> None:
        self._validate()

    def _validate(self) -> None:
        _assert_enum("room_type", self.room_type, RoomType)
        _assert_enum("sub_type", self.sub_type, RoomSubType)
        _assert_enum("overall_condition", self.overall_condition, RoomOverallCondition)
        _assert_enum("flooring", self.flooring, RoomFlooring)
        _assert_enum("glazing", self.glazing, RoomGlazing)
        _assert_enum_list("exposures", self.exposures, Exposure)
        _assert_enum_list("equipments", self.equipments, RoomEquipment)
        if self.surface_area is not None and self.surface_area < 0:
            raise InvalidEnumValueError("surface_area", str(self.surface_area))

    @classmethod
    def add(cls, room_id: RoomId, property_id: PropertyId, room_type: str, **kwargs) -> "PropertyRoom":
        return cls(room_id=room_id, property_id=property_id, room_type=room_type, **kwargs)

    def change(self, **kwargs) -> None:
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._validate()

    def remove(self) -> None:
        pass
