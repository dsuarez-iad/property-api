from dataclasses import dataclass
from typing import Optional

from ..exceptions import InvalidEnumValueError
from ..enums.overall_information_enums import Exposure, PropertyOverallCondition
from ..value_objects.property_id import PropertyId


@dataclass
class PropertyOverallInformation:
    property_id: PropertyId
    administrative_reference: Optional[str] = None
    description: Optional[str] = None
    taxes: Optional[float] = None
    charges: Optional[float] = None
    construction_year: Optional[int] = None
    joint_ownership_sides: Optional[bool] = None
    easement: Optional[bool] = None
    exposures: Optional[list] = None
    stories: Optional[int] = None
    has_single_storey: Optional[bool] = None
    level_in_building: Optional[int] = None
    building_levels_count: Optional[int] = None
    number_of_apartments: Optional[int] = None
    number_of_possible_constructions: Optional[int] = None
    rooms_count: Optional[int] = None
    overall_condition: Optional[str] = None

    def __post_init__(self) -> None:
        self._validate()

    def _validate(self) -> None:
        valid_exposures = {e.value for e in Exposure}
        for exp in (self.exposures or []):
            if exp not in valid_exposures:
                raise InvalidEnumValueError("exposures", exp)
        if self.overall_condition is not None:
            valid_conditions = {e.value for e in PropertyOverallCondition}
            if self.overall_condition not in valid_conditions:
                raise InvalidEnumValueError("overall_condition", self.overall_condition)

    @classmethod
    def create(cls, property_id: PropertyId, **kwargs) -> "PropertyOverallInformation":
        return cls(property_id=property_id, **kwargs)

    def change(self, **kwargs) -> None:
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._validate()
