from dataclasses import dataclass

from ...domain.exceptions import RoomNotFoundError
from ...domain.repositories.room_repository import RoomRepository
from ...domain.value_objects.room_id import RoomId


@dataclass
class DeleteRoomRequest:
    room_id: str


class DeleteRoom:
    def __init__(self, repo: RoomRepository) -> None:
        self._repo = repo

    def execute(self, request: DeleteRoomRequest) -> None:
        rid = RoomId(request.room_id)
        room = self._repo.get(rid)
        if room is None:
            raise RoomNotFoundError(request.room_id)
        room.remove()
        self._repo.delete(rid)
