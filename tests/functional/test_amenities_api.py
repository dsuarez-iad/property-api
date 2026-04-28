import pytest
from fastapi.testclient import TestClient

from property.adapters.repositories.in_memory_amenities_repository import InMemoryAmenitiesRepository
from property.domain.value_objects.property_id import PropertyId
from property.frameworks.fastapi import dependencies
from property.frameworks.fastapi.app import app

VALID_PAYLOAD = {
    "residence": True,
    "security": ["alarm-or-video", "intercom"],
    "heating_system": ["individual"],
    "heating_distribution": ["radiators"],
    "heating_power_supply": ["natural-gas"],
    "comfort": ["elevator"],
}


@pytest.fixture(autouse=True)
def reset_repositories():
    dependencies._amenities_repo = InMemoryAmenitiesRepository()
    yield


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def property_id():
    return str(PropertyId.generate())


class TestGetAmenities:
    def test_returns_200_with_empty_amenities_when_not_found(self, client, property_id):
        response = client.get(f"/properties/{property_id}/amenities")
        assert response.status_code == 200
        assert response.json()["security"] == []

    def test_returns_existing_amenities(self, client, property_id):
        client.put(f"/properties/{property_id}/amenities", json=VALID_PAYLOAD)
        response = client.get(f"/properties/{property_id}/amenities")
        assert response.json()["residence"] is True
        assert "alarm-or-video" in response.json()["security"]


class TestPutAmenities:
    def test_creates_amenities_and_returns_200(self, client, property_id):
        response = client.put(f"/properties/{property_id}/amenities", json=VALID_PAYLOAD)
        assert response.status_code == 200
        assert response.json()["residence"] is True

    def test_returns_422_for_invalid_security_value(self, client, property_id):
        response = client.put(f"/properties/{property_id}/amenities", json={
            "security": ["not-a-real-value"],
        })
        assert response.status_code == 422


class TestPatchAmenities:
    def test_returns_404_when_not_found(self, client, property_id):
        response = client.patch(f"/properties/{property_id}/amenities", json={"residence": True})
        assert response.status_code == 404

    def test_partially_updates_amenities(self, client, property_id):
        client.put(f"/properties/{property_id}/amenities", json=VALID_PAYLOAD)
        response = client.patch(f"/properties/{property_id}/amenities", json={"closed_residence": True})
        assert response.status_code == 200
        assert response.json()["closed_residence"] is True
        assert response.json()["residence"] is True
