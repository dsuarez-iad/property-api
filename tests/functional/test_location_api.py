import pytest
from fastapi.testclient import TestClient

from property.adapters.repositories.in_memory_location_repository import InMemoryLocationRepository
from property.domain.entities.property_location import PropertyLocation
from property.domain.value_objects.property_id import PropertyId
from property.frameworks.fastapi import dependencies
from property.frameworks.fastapi.app import app

VALID_LOCATION_PAYLOAD = {
    "street_name": "Rue de la Paix",
    "postal_code": "75001",
    "city": "Paris",
    "country": "France",
    "country_code": "FR",
}


@pytest.fixture(autouse=True)
def reset_repositories():
    dependencies._location_repo = InMemoryLocationRepository()
    yield


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture
def property_id() -> str:
    return str(PropertyId.generate())


@pytest.fixture
def property_with_location(property_id) -> str:
    location = PropertyLocation.create(
        property_id=PropertyId(property_id),
        street_name="Rue de la Paix",
        postal_code="75001",
        city="Paris",
        country="France",
        country_code="FR",
    )
    dependencies._location_repo.save(location)
    return property_id


class TestGetLocation:
    def test_returns_404_when_not_found(self, client, property_id):
        response = client.get(f"/properties/{property_id}/location")
        assert response.status_code == 404

    def test_returns_200_with_location_data_when_found(self, client, property_with_location):
        response = client.get(f"/properties/{property_with_location}/location")
        assert response.status_code == 200
        data = response.json()
        assert data["street_name"] == "Rue de la Paix"
        assert data["city"] == "Paris"
        assert data["postal_code"] == "75001"


class TestPutLocation:
    def test_creates_location_and_returns_200(self, client, property_id):
        response = client.put(f"/properties/{property_id}/location", json=VALID_LOCATION_PAYLOAD)
        assert response.status_code == 200
        data = response.json()
        assert data["street_name"] == "Rue de la Paix"
        assert data["city"] == "Paris"

    def test_replaces_existing_location(self, client, property_with_location):
        new_payload = {
            "street_name": "Cours Mirabeau",
            "postal_code": "13100",
            "city": "Aix-en-Provence",
            "country": "France",
            "country_code": "FR",
        }
        response = client.put(f"/properties/{property_with_location}/location", json=new_payload)
        assert response.status_code == 200
        assert response.json()["city"] == "Aix-en-Provence"

    def test_returns_422_for_invalid_french_postal_code(self, client, property_id):
        payload = {**VALID_LOCATION_PAYLOAD, "postal_code": "7500"}
        response = client.put(f"/properties/{property_id}/location", json=payload)
        assert response.status_code == 422

    def test_accepts_valid_spanish_postal_code(self, client, property_id):
        payload = {
            "street_name": "Calle Mayor",
            "postal_code": "28001",
            "city": "Madrid",
            "country": "Spain",
            "country_code": "ES",
        }
        response = client.put(f"/properties/{property_id}/location", json=payload)
        assert response.status_code == 200

    def test_accepts_valid_portuguese_postal_code(self, client, property_id):
        payload = {
            "street_name": "Rua Augusta",
            "postal_code": "1000-001",
            "city": "Lisbon",
            "country": "Portugal",
            "country_code": "PT",
        }
        response = client.put(f"/properties/{property_id}/location", json=payload)
        assert response.status_code == 200

    def test_latitude_and_longitude_are_floats(self, client, property_id):
        payload = {**VALID_LOCATION_PAYLOAD, "latitude": 48.8566, "longitude": 2.3522}
        response = client.put(f"/properties/{property_id}/location", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["latitude"] == 48.8566
        assert data["longitude"] == 2.3522


class TestPatchLocation:
    def test_partially_updates_location(self, client, property_with_location):
        response = client.patch(
            f"/properties/{property_with_location}/location",
            json={"city": "Lyon"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["city"] == "Lyon"
        assert data["street_name"] == "Rue de la Paix"

    def test_returns_404_when_location_does_not_exist(self, client, property_id):
        response = client.patch(
            f"/properties/{property_id}/location",
            json={"city": "Lyon"},
        )
        assert response.status_code == 404

    def test_preserves_optional_fields_not_in_request(self, client, property_id):
        client.put(f"/properties/{property_id}/location", json={
            **VALID_LOCATION_PAYLOAD,
            "latitude": 48.8566,
            "longitude": 2.3522,
        })
        response = client.patch(
            f"/properties/{property_id}/location",
            json={"city": "Lyon"},
        )
        data = response.json()
        assert data["latitude"] == 48.8566
        assert data["longitude"] == 2.3522
