import pytest

from property.domain.entities.property_room import PropertyRoom
from property.domain.exceptions import InvalidEnumValueError
from property.domain.value_objects.property_id import PropertyId
from property.domain.value_objects.room_id import RoomId


def make_room(**overrides) -> PropertyRoom:
    defaults = dict(
        room_id=RoomId.generate(),
        property_id=PropertyId.generate(),
        room_type="bedroom",
    )
    return PropertyRoom.add(**{**defaults, **overrides})


class TestPropertyRoomCreation:
    def test_creates_with_required_fields(self):
        r = make_room()
        assert r.room_type == "bedroom"
        assert r.denomination == ""

    def test_raises_on_invalid_room_type(self):
        with pytest.raises(InvalidEnumValueError):
            make_room(room_type="not-a-type")

    def test_raises_on_negative_surface_area(self):
        with pytest.raises(InvalidEnumValueError):
            make_room(surface_area=-5.0)

    def test_raises_on_invalid_flooring(self):
        with pytest.raises(InvalidEnumValueError):
            make_room(flooring="marble")


class TestPropertyRoomChange:
    def test_updates_denomination(self):
        r = make_room()
        r.change(room_type="bedroom", denomination="Master bedroom", sub_type=None,
                 surface_area=None, description=None, exposures=None, storey=None,
                 equipments=None, overall_condition=None, flooring=None, glazing=None)
        assert r.denomination == "Master bedroom"

    def test_raises_on_invalid_value_in_change(self):
        r = make_room()
        with pytest.raises(InvalidEnumValueError):
            r.change(room_type="invalid-type", denomination="", sub_type=None,
                     surface_area=None, description=None, exposures=None, storey=None,
                     equipments=None, overall_condition=None, flooring=None, glazing=None)

    def test_remove_is_a_noop(self):
        r = make_room()
        r.remove()
