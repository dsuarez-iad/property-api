from dataclasses import dataclass

from ...domain.entities.property_room import PropertyRoom
from ...domain.repositories.room_repository import RoomRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class ListRoomsRequest:
    property_id: str


class ListRooms:
    def __init__(self, repo: RoomRepository) -> None:
        self._repo = repo

    def execute(self, request: ListRoomsRequest) -> list[PropertyRoom]:
        return self._repo.list_by_property_id(PropertyId(request.property_id))
