import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from property.adapters.repositories.in_memory_room_repository import InMemoryRoomRepository
from property.application.use_cases.add_room import AddRoom, AddRoomRequest
from property.application.use_cases.delete_room import DeleteRoom, DeleteRoomRequest
from property.application.use_cases.list_rooms import ListRooms, ListRoomsRequest
from property.application.use_cases.update_room import UpdateRoom, UpdateRoomRequest
from property.domain.value_objects.property_id import PropertyId

scenarios("room_management.feature")


@pytest.fixture
def room_repo():
    return InMemoryRoomRepository()


@pytest.fixture
def ctx():
    return {"raised_error": None, "rooms": [], "room": None}


@given("a property without any rooms")
def property_without_rooms(ctx):
    ctx["property_id"] = str(PropertyId.generate())


@given(parsers.parse('a property with a room of type "{room_type}"'))
def property_with_room(room_repo, ctx, room_type):
    pid = str(PropertyId.generate())
    ctx["property_id"] = pid
    room = AddRoom(room_repo).execute(AddRoomRequest(property_id=pid, room_type=room_type))
    ctx["room"] = room


@when("the agent lists the rooms")
def list_rooms(room_repo, ctx):
    ctx["rooms"] = ListRooms(room_repo).execute(ListRoomsRequest(property_id=ctx["property_id"]))


@when(parsers.parse('the agent adds a room of type "{room_type}" with denomination "{denomination}"'))
def add_room(room_repo, ctx, room_type, denomination):
    try:
        room = AddRoom(room_repo).execute(AddRoomRequest(
            property_id=ctx["property_id"],
            room_type=room_type,
            denomination=denomination,
        ))
        ctx["room"] = room
    except Exception as e:
        ctx["raised_error"] = e


@when(parsers.parse('the agent patches the room denomination to "{denomination}"'))
def patch_room_denomination(room_repo, ctx, denomination):
    ctx["room"] = UpdateRoom(room_repo).execute(UpdateRoomRequest(
        room_id=str(ctx["room"].room_id),
        denomination=denomination,
    ))


@when("the agent deletes the room")
def delete_room(room_repo, ctx):
    DeleteRoom(room_repo).execute(DeleteRoomRequest(room_id=str(ctx["room"].room_id)))


@when(parsers.parse('the agent tries to add a room with invalid type "{room_type}"'))
def try_add_invalid_room(room_repo, ctx, room_type):
    try:
        AddRoom(room_repo).execute(AddRoomRequest(
            property_id=ctx["property_id"],
            room_type=room_type,
        ))
    except Exception as e:
        ctx["raised_error"] = e


@then("an empty list of rooms is returned")
def check_empty_rooms(ctx):
    assert ctx["rooms"] == []


@then(parsers.parse("the property has {count:d} room"))
@then(parsers.parse("the property has {count:d} rooms"))
def check_room_count(room_repo, ctx, count):
    rooms = ListRooms(room_repo).execute(ListRoomsRequest(property_id=ctx["property_id"]))
    assert len(rooms) == count


@then(parsers.parse('the room has denomination "{denomination}"'))
def check_room_denomination(ctx, denomination):
    assert ctx["room"].denomination == denomination


@then(parsers.parse('the room denomination is "{denomination}"'))
def check_updated_denomination(room_repo, ctx, denomination):
    from property.application.use_cases.get_room import GetRoom, GetRoomRequest
    room = GetRoom(room_repo).execute(GetRoomRequest(room_id=str(ctx["room"].room_id)))
    assert room.denomination == denomination


@then(parsers.parse('the room type is still "{room_type}"'))
def check_room_type(room_repo, ctx, room_type):
    from property.application.use_cases.get_room import GetRoom, GetRoomRequest
    room = GetRoom(room_repo).execute(GetRoomRequest(room_id=str(ctx["room"].room_id)))
    assert room.room_type == room_type


@then(parsers.parse('an "{error_class}" is raised'))
def check_error_raised(ctx, error_class):
    assert ctx["raised_error"] is not None
    assert type(ctx["raised_error"]).__name__ == error_class
