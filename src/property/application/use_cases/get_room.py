from dataclasses import dataclass
from typing import Optional

from ...domain.entities.property_room import PropertyRoom
from ...domain.exceptions import RoomNotFoundError
from ...domain.repositories.room_repository import RoomRepository
from ...domain.value_objects.room_id import RoomId


@dataclass
class GetRoomRequest:
    room_id: str


class GetRoom:
    def __init__(self, repo: RoomRepository) -> None:
        self._repo = repo

    def execute(self, request: GetRoomRequest) -> PropertyRoom:
        room = self._repo.get(RoomId(request.room_id))
        if room is None:
            raise RoomNotFoundError(request.room_id)
        return room
