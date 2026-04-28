from typing import Optional

from pydantic import BaseModel

from ....domain.enums.overall_information_enums import Exposure
from ....domain.enums.room_enums import (
    RoomEquipment,
    RoomFlooring,
    RoomGlazing,
    RoomOverallCondition,
    RoomSubType,
    RoomType,
)


class RoomRequest(BaseModel):
    room_type: RoomType
    sub_type: Optional[RoomSubType] = None
    denomination: str = ""
    surface_area: Optional[float] = None
    description: Optional[str] = None
    exposures: Optional[list[Exposure]] = None
    storey: Optional[int] = None
    equipments: Optional[list[RoomEquipment]] = None
    overall_condition: Optional[RoomOverallCondition] = None
    flooring: Optional[RoomFlooring] = None
    glazing: Optional[RoomGlazing] = None


class RoomPatchRequest(BaseModel):
    room_type: Optional[RoomType] = None
    sub_type: Optional[RoomSubType] = None
    denomination: Optional[str] = None
    surface_area: Optional[float] = None
    description: Optional[str] = None
    exposures: Optional[list[Exposure]] = None
    storey: Optional[int] = None
    equipments: Optional[list[RoomEquipment]] = None
    overall_condition: Optional[RoomOverallCondition] = None
    flooring: Optional[RoomFlooring] = None
    glazing: Optional[RoomGlazing] = None


class RoomResponse(BaseModel):
    room_id: str
    property_id: str
    room_type: str
    sub_type: Optional[str] = None
    denomination: str = ""
    surface_area: Optional[float] = None
    description: Optional[str] = None
    exposures: Optional[list[str]] = None
    storey: Optional[int] = None
    equipments: Optional[list[str]] = None
    overall_condition: Optional[str] = None
    flooring: Optional[str] = None
    glazing: Optional[str] = None
