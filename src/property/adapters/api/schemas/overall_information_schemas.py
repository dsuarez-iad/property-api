from typing import Optional

from pydantic import BaseModel

from ....domain.enums.overall_information_enums import Exposure, PropertyOverallCondition


class OverallInformationRequest(BaseModel):
    administrative_reference: Optional[str] = None
    description: Optional[str] = None
    taxes: Optional[float] = None
    charges: Optional[float] = None
    construction_year: Optional[int] = None
    joint_ownership_sides: Optional[bool] = None
    easement: Optional[bool] = None
    exposures: Optional[list[Exposure]] = None
    stories: Optional[int] = None
    has_single_storey: Optional[bool] = None
    level_in_building: Optional[int] = None
    building_levels_count: Optional[int] = None
    number_of_apartments: Optional[int] = None
    number_of_possible_constructions: Optional[int] = None
    rooms_count: Optional[int] = None
    overall_condition: Optional[PropertyOverallCondition] = None


class OverallInformationResponse(BaseModel):
    property_id: str
    administrative_reference: Optional[str] = None
    description: Optional[str] = None
    taxes: Optional[float] = None
    charges: Optional[float] = None
    construction_year: Optional[int] = None
    joint_ownership_sides: Optional[bool] = None
    easement: Optional[bool] = None
    exposures: Optional[list[str]] = None
    stories: Optional[int] = None
    has_single_storey: Optional[bool] = None
    level_in_building: Optional[int] = None
    building_levels_count: Optional[int] = None
    number_of_apartments: Optional[int] = None
    number_of_possible_constructions: Optional[int] = None
    rooms_count: Optional[int] = None
    overall_condition: Optional[str] = None
