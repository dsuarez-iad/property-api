from dataclasses import dataclass
from typing import Optional

from .._merge import merge
from ...domain.entities.property_room import PropertyRoom
from ...domain.exceptions import RoomNotFoundError
from ...domain.repositories.room_repository import RoomRepository
from ...domain.value_objects.room_id import RoomId


@dataclass
class UpdateRoomRequest:
    room_id: str
    room_type: Optional[str] = None
    sub_type: Optional[str] = None
    denomination: Optional[str] = None
    surface_area: Optional[float] = None
    description: Optional[str] = None
    exposures: Optional[list] = None
    storey: Optional[int] = None
    equipments: Optional[list] = None
    overall_condition: Optional[str] = None
    flooring: Optional[str] = None
    glazing: Optional[str] = None
    allow_replace: bool = False


class UpdateRoom:
    def __init__(self, repo: RoomRepository) -> None:
        self._repo = repo

    def execute(self, request: UpdateRoomRequest) -> PropertyRoom:
        room = self._repo.get(RoomId(request.room_id))
        if room is None:
            raise RoomNotFoundError(request.room_id)

        is_replace = request.allow_replace
        kwargs = {
            "room_type": merge(request.room_type, room.room_type, is_replace=is_replace),
            "sub_type": merge(request.sub_type, room.sub_type, is_replace=is_replace),
            "denomination": merge(request.denomination, room.denomination, is_replace=is_replace),
            "surface_area": merge(request.surface_area, room.surface_area, is_replace=is_replace),
            "description": merge(request.description, room.description, is_replace=is_replace),
            "exposures": merge(request.exposures, room.exposures, is_replace=is_replace),
            "storey": merge(request.storey, room.storey, is_replace=is_replace),
            "equipments": merge(request.equipments, room.equipments, is_replace=is_replace),
            "overall_condition": merge(request.overall_condition, room.overall_condition, is_replace=is_replace),
            "flooring": merge(request.flooring, room.flooring, is_replace=is_replace),
            "glazing": merge(request.glazing, room.glazing, is_replace=is_replace),
        }
        room.change(**kwargs)
        self._repo.save(room)
        return room
