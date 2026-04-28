import pytest

from property.adapters.repositories.in_memory_location_repository import InMemoryLocationRepository
from property.application.use_cases.update_location import UpdateLocation, UpdateLocationRequest
from property.domain.entities.property_location import PropertyLocation
from property.domain.exceptions import InvalidPostalCodeError, LocationNotFoundError
from property.domain.value_objects.property_id import PropertyId


@pytest.fixture
def location_repo() -> InMemoryLocationRepository:
    return InMemoryLocationRepository()


@pytest.fixture
def use_case(location_repo) -> UpdateLocation:
    return UpdateLocation(location_repo)


def make_request(**overrides) -> UpdateLocationRequest:
    defaults = dict(
        property_id=str(PropertyId.generate()),
        street_name="Rue de la Paix",
        postal_code="75001",
        city="Paris",
        country="France",
        country_code="FR",
    )
    return UpdateLocationRequest(**{**defaults, **overrides})


class TestPostalCodeValidation:
    def test_accepts_valid_french_postal_code(self, use_case):
        use_case.execute(make_request(postal_code="75001", country_code="FR"))

    def test_rejects_invalid_french_postal_code(self, use_case):
        with pytest.raises(InvalidPostalCodeError):
            use_case.execute(make_request(postal_code="7500", country_code="FR"))

    def test_accepts_valid_spanish_postal_code(self, use_case):
        use_case.execute(make_request(postal_code="28001", country_code="ES"))

    def test_rejects_invalid_spanish_postal_code(self, use_case):
        with pytest.raises(InvalidPostalCodeError):
            use_case.execute(make_request(postal_code="00000", country_code="ES"))

    def test_accepts_valid_portuguese_postal_code(self, use_case):
        use_case.execute(make_request(postal_code="1000-001", country_code="PT"))

    def test_rejects_invalid_portuguese_postal_code(self, use_case):
        with pytest.raises(InvalidPostalCodeError):
            use_case.execute(make_request(postal_code="1000001", country_code="PT"))

    def test_skips_validation_for_unknown_country(self, use_case):
        use_case.execute(make_request(postal_code="ANYCODE", country_code="US"))


class TestCreateLocation:
    def test_creates_location_when_it_does_not_exist(self, use_case, location_repo):
        property_id = str(PropertyId.generate())
        use_case.execute(make_request(property_id=property_id))
        assert location_repo.get_by_property_id(PropertyId(property_id)) is not None

    def test_returns_the_saved_location_data(self, use_case):
        response = use_case.execute(make_request(street_name="Rue de la Paix", city="Paris"))
        assert response.street_name == "Rue de la Paix"
        assert response.city == "Paris"


class TestReplaceLocation:
    def test_replaces_existing_location(self, use_case, location_repo):
        property_id = str(PropertyId.generate())
        use_case.execute(make_request(property_id=property_id, street_name="Rue de la Paix"))
        use_case.execute(make_request(property_id=property_id, street_name="Avenue Montaigne", postal_code="75008"))

        saved = location_repo.get_by_property_id(PropertyId(property_id))
        assert saved.street_name == "Avenue Montaigne"


class TestPatchLocation:
    def test_raises_error_when_location_does_not_exist(self, use_case):
        with pytest.raises(LocationNotFoundError):
            use_case.execute(UpdateLocationRequest(
                property_id=str(PropertyId.generate()),
                allow_create=False,
                street_name="Rue de la Paix",
                postal_code="75001",
                city="Paris",
                country="France",
                country_code="FR",
            ))

    def test_preserves_existing_fields_when_not_provided(self, use_case, location_repo):
        property_id = str(PropertyId.generate())
        use_case.execute(make_request(property_id=property_id, city="Paris", latitude=48.8566))
        use_case.execute(UpdateLocationRequest(
            property_id=property_id,
            city="Lyon",
            allow_create=False,
        ))
        saved = location_repo.get_by_property_id(PropertyId(property_id))
        assert saved.city == "Lyon"
        assert saved.latitude == 48.8566
