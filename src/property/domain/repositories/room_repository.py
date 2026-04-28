from abc import ABC, abstractmethod
from typing import Optional

from ..entities.property_room import PropertyRoom
from ..value_objects.property_id import PropertyId
from ..value_objects.room_id import RoomId


class RoomRepository(ABC):
    @abstractmethod
    def get(self, room_id: RoomId) -> Optional[PropertyRoom]: ...

    @abstractmethod
    def list_by_property_id(self, property_id: PropertyId) -> list[PropertyRoom]: ...

    @abstractmethod
    def save(self, room: PropertyRoom) -> None: ...

    @abstractmethod
    def delete(self, room_id: RoomId) -> None: ...
