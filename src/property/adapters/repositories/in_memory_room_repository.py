from typing import Optional

from ...domain.entities.property_room import PropertyRoom
from ...domain.repositories.room_repository import RoomRepository
from ...domain.value_objects.property_id import PropertyId
from ...domain.value_objects.room_id import RoomId


class InMemoryRoomRepository(RoomRepository):
    def __init__(self) -> None:
        self._store: dict[str, PropertyRoom] = {}

    def get(self, room_id: RoomId) -> Optional[PropertyRoom]:
        return self._store.get(str(room_id))

    def list_by_property_id(self, property_id: PropertyId) -> list[PropertyRoom]:
        return [r for r in self._store.values() if str(r.property_id) == str(property_id)]

    def save(self, room: PropertyRoom) -> None:
        self._store[str(room.room_id)] = room

    def delete(self, room_id: RoomId) -> None:
        self._store.pop(str(room_id), None)
