import pytest

from property.domain.entities.property_amenities import PropertyAmenities
from property.domain.exceptions import InvalidEnumValueError
from property.domain.value_objects.property_id import PropertyId


def make_amenities(**overrides) -> PropertyAmenities:
    return PropertyAmenities.create(property_id=PropertyId.generate(), **overrides)


class TestPropertyAmenitiesCreation:
    def test_creates_with_defaults(self):
        a = make_amenities()
        assert a.residence is None
        assert a.security == []

    def test_accepts_valid_security_values(self):
        a = make_amenities(security=["alarm-or-video", "intercom"])
        assert len(a.security) == 2

    def test_raises_on_invalid_security_value(self):
        with pytest.raises(InvalidEnumValueError):
            make_amenities(security=["not-a-valid-value"])

    def test_raises_on_invalid_heating_system(self):
        with pytest.raises(InvalidEnumValueError):
            make_amenities(heating_system=["invalid"])


class TestPropertyAmenitiesChange:
    def test_updates_residence(self):
        a = make_amenities()
        a.change(residence=True, closed_residence=False, security=[], heating_system=[],
                 heating_distribution=[], heating_power_supply=[], comfort=[])
        assert a.residence is True

    def test_raises_on_invalid_value_in_change(self):
        a = make_amenities()
        with pytest.raises(InvalidEnumValueError):
            a.change(residence=None, closed_residence=None, security=["bad"],
                     heating_system=[], heating_distribution=[], heating_power_supply=[], comfort=[])
