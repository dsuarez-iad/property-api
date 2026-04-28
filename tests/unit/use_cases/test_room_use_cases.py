import pytest

from property.adapters.repositories.in_memory_room_repository import InMemoryRoomRepository
from property.application.use_cases.add_room import AddRoom, AddRoomRequest
from property.application.use_cases.delete_room import DeleteRoom, DeleteRoomRequest
from property.application.use_cases.get_room import GetRoom, GetRoomRequest
from property.application.use_cases.list_rooms import ListRooms, ListRoomsRequest
from property.application.use_cases.update_room import UpdateRoom, UpdateRoomRequest
from property.domain.exceptions import RoomNotFoundError
from property.domain.value_objects.property_id import PropertyId


@pytest.fixture
def repo():
    return InMemoryRoomRepository()


@pytest.fixture
def add_use_case(repo):
    return AddRoom(repo)


class TestAddRoom:
    def test_adds_room_and_returns_it(self, add_use_case):
        pid = str(PropertyId.generate())
        room = add_use_case.execute(AddRoomRequest(property_id=pid, room_type="bedroom"))
        assert room.room_type == "bedroom"
        assert str(room.property_id) == pid

    def test_assigns_new_room_id(self, add_use_case):
        pid = str(PropertyId.generate())
        r1 = add_use_case.execute(AddRoomRequest(property_id=pid, room_type="bedroom"))
        r2 = add_use_case.execute(AddRoomRequest(property_id=pid, room_type="kitchen"))
        assert str(r1.room_id) != str(r2.room_id)


class TestListRooms:
    def test_returns_rooms_for_property(self, repo, add_use_case):
        pid = str(PropertyId.generate())
        add_use_case.execute(AddRoomRequest(property_id=pid, room_type="bedroom"))
        add_use_case.execute(AddRoomRequest(property_id=pid, room_type="kitchen"))
        rooms = ListRooms(repo).execute(ListRoomsRequest(property_id=pid))
        assert len(rooms) == 2

    def test_does_not_return_rooms_from_other_property(self, repo, add_use_case):
        pid1 = str(PropertyId.generate())
        pid2 = str(PropertyId.generate())
        add_use_case.execute(AddRoomRequest(property_id=pid1, room_type="bedroom"))
        rooms = ListRooms(repo).execute(ListRoomsRequest(property_id=pid2))
        assert len(rooms) == 0


class TestGetRoom:
    def test_raises_when_not_found(self, repo):
        from property.domain.value_objects.room_id import RoomId
        with pytest.raises(RoomNotFoundError):
            GetRoom(repo).execute(GetRoomRequest(room_id=str(RoomId.generate())))

    def test_returns_room(self, repo, add_use_case):
        pid = str(PropertyId.generate())
        added = add_use_case.execute(AddRoomRequest(property_id=pid, room_type="bathroom"))
        found = GetRoom(repo).execute(GetRoomRequest(room_id=str(added.room_id)))
        assert found.room_type == "bathroom"


class TestUpdateRoom:
    def test_patches_denomination(self, repo, add_use_case):
        pid = str(PropertyId.generate())
        room = add_use_case.execute(AddRoomRequest(property_id=pid, room_type="bedroom", denomination="Room 1"))
        UpdateRoom(repo).execute(UpdateRoomRequest(room_id=str(room.room_id), denomination="Master"))
        updated = repo.get(room.room_id)
        assert updated.denomination == "Master"
        assert updated.room_type == "bedroom"

    def test_raises_when_not_found(self, repo):
        from property.domain.value_objects.room_id import RoomId
        with pytest.raises(RoomNotFoundError):
            UpdateRoom(repo).execute(UpdateRoomRequest(room_id=str(RoomId.generate()), room_type="bedroom"))


class TestDeleteRoom:
    def test_deletes_room(self, repo, add_use_case):
        pid = str(PropertyId.generate())
        room = add_use_case.execute(AddRoomRequest(property_id=pid, room_type="bedroom"))
        DeleteRoom(repo).execute(DeleteRoomRequest(room_id=str(room.room_id)))
        assert repo.get(room.room_id) is None

    def test_raises_when_not_found(self, repo):
        from property.domain.value_objects.room_id import RoomId
        with pytest.raises(RoomNotFoundError):
            DeleteRoom(repo).execute(DeleteRoomRequest(room_id=str(RoomId.generate())))
