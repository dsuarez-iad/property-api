import pytest

from property.domain.entities.property_location import PropertyLocation
from property.domain.exceptions import InvalidPostalCodeError
from property.domain.value_objects.property_id import PropertyId


def make_location(**overrides) -> PropertyLocation:
    defaults = dict(
        property_id=PropertyId.generate(),
        street_name="Rue de la Paix",
        postal_code="75001",
        city="Paris",
        country="France",
        country_code="FR",
    )
    return PropertyLocation.create(**{**defaults, **overrides})


class TestPropertyLocationCreation:
    def test_creates_location_with_required_fields(self):
        location = make_location()
        assert location.street_name == "Rue de la Paix"
        assert location.postal_code == "75001"
        assert location.city == "Paris"

    def test_optional_fields_default_to_none(self):
        location = make_location()
        assert location.street_number is None
        assert location.latitude is None
        assert location.longitude is None

    def test_latitude_and_longitude_are_floats(self):
        location = make_location(latitude=48.8698, longitude=2.3309)
        assert location.latitude == 48.8698
        assert isinstance(location.latitude, float)

    def test_rejects_invalid_postal_code(self):
        with pytest.raises(InvalidPostalCodeError):
            make_location(postal_code="7500", country_code="FR")


class TestPropertyLocationChange:
    def test_updates_required_fields(self):
        location = make_location()
        location.change(
            street_name="Avenue Montaigne",
            postal_code="75008",
            city="Paris",
            country="France",
            country_code="FR",
        )
        assert location.street_name == "Avenue Montaigne"
        assert location.postal_code == "75008"

    def test_updates_optional_fields(self):
        location = make_location()
        location.change(
            street_name="Rue de la Paix",
            postal_code="75001",
            city="Paris",
            country="France",
            country_code="FR",
            latitude=48.8698,
            longitude=2.3309,
        )
        assert location.latitude == 48.8698
        assert location.longitude == 2.3309

    def test_rejects_invalid_postal_code_on_change(self):
        location = make_location()
        with pytest.raises(InvalidPostalCodeError):
            location.change(
                street_name="Rue Test",
                postal_code="7500",
                city="Paris",
                country="France",
                country_code="FR",
            )
