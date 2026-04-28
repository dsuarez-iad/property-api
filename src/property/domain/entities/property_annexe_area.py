from dataclasses import dataclass
from typing import Optional

from ..exceptions import InvalidEnumValueError
from ..enums.annexe_area_enums import AnnexeAreaEquipment, AnnexeAreaOverallCondition, AnnexeAreaType
from ..enums.overall_information_enums import Exposure
from ..value_objects.annexe_area_id import AnnexeAreaId
from ..value_objects.property_id import PropertyId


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
class PropertyAnnexeArea:
    annexe_area_id: AnnexeAreaId
    property_id: PropertyId
    annexe_area_type: str
    denomination: Optional[str] = None
    surface_area: Optional[float] = None
    overall_condition: Optional[str] = None
    description: Optional[str] = None
    exposures: Optional[list] = None
    equipments: Optional[list] = None

    def __post_init__(self) -> None:
        self._validate()

    def _validate(self) -> None:
        _assert_enum("annexe_area_type", self.annexe_area_type, AnnexeAreaType)
        _assert_enum("overall_condition", self.overall_condition, AnnexeAreaOverallCondition)
        _assert_enum_list("exposures", self.exposures, Exposure)
        _assert_enum_list("equipments", self.equipments, AnnexeAreaEquipment)
        if self.surface_area is not None and self.surface_area < 0:
            raise InvalidEnumValueError("surface_area", str(self.surface_area))

    @classmethod
    def add(cls, annexe_area_id: AnnexeAreaId, property_id: PropertyId, annexe_area_type: str, **kwargs) -> "PropertyAnnexeArea":
        return cls(annexe_area_id=annexe_area_id, property_id=property_id, annexe_area_type=annexe_area_type, **kwargs)

    def change(self, **kwargs) -> None:
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._validate()
