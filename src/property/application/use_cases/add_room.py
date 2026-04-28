from dataclasses import dataclass
from typing import Optional

from ...domain.entities.property_room import PropertyRoom
from ...domain.repositories.room_repository import RoomRepository
from ...domain.value_objects.property_id import PropertyId
from ...domain.value_objects.room_id import RoomId


@dataclass
class AddRoomRequest:
    property_id: str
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


class AddRoom:
    def __init__(self, repo: RoomRepository) -> None:
        self._repo = repo

    def execute(self, request: AddRoomRequest) -> PropertyRoom:
        room_id = RoomId.generate()
        room = PropertyRoom.add(
            room_id=room_id,
            property_id=PropertyId(request.property_id),
            room_type=request.room_type,
            sub_type=request.sub_type,
            denomination=request.denomination,
            surface_area=request.surface_area,
            description=request.description,
            exposures=request.exposures,
            storey=request.storey,
            equipments=request.equipments,
            overall_condition=request.overall_condition,
            flooring=request.flooring,
            glazing=request.glazing,
        )
        self._repo.save(room)
        return room
