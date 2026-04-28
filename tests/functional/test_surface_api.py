import pytest
from fastapi.testclient import TestClient

from property.adapters.repositories.in_memory_surface_repository import InMemorySurfaceRepository
from property.frameworks.fastapi import dependencies
from property.frameworks.fastapi.app import app
from property.domain.value_objects.property_id import PropertyId


@pytest.fixture(autouse=True)
def reset_repositories():
    dependencies._surface_repo = InMemorySurfaceRepository()
    yield


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def property_id():
    return str(PropertyId.generate())


class TestGetSurface:
    def test_returns_200_with_empty_surface_when_not_found(self, client, property_id):
        response = client.get(f"/properties/{property_id}/surface")
        assert response.status_code == 200
        assert response.json()["property_id"] == property_id
        assert response.json()["living_area"] is None

    def test_returns_existing_surface(self, client, property_id):
        client.put(f"/properties/{property_id}/surface", json={"living_area": 80.5})
        response = client.get(f"/properties/{property_id}/surface")
        assert response.json()["living_area"] == 80.5


class TestPutSurface:
    def test_creates_surface_and_returns_200(self, client, property_id):
        response = client.put(f"/properties/{property_id}/surface", json={"living_area": 80.5})
        assert response.status_code == 200
        assert response.json()["living_area"] == 80.5

    def test_replaces_existing_surface(self, client, property_id):
        client.put(f"/properties/{property_id}/surface", json={"living_area": 80.5})
        response = client.put(f"/properties/{property_id}/surface", json={"plot_area": 200.0})
        assert response.status_code == 200
        assert response.json()["living_area"] is None
        assert response.json()["plot_area"] == 200.0

    def test_returns_main_surface_type(self, client, property_id):
        response = client.put(f"/properties/{property_id}/surface", json={"living_area": 80.5})
        assert response.json()["main_surface_type"] == "livingArea"
        assert response.json()["main_surface"] == 80.5


class TestPatchSurface:
    def test_returns_404_when_not_found(self, client, property_id):
        response = client.patch(f"/properties/{property_id}/surface", json={"living_area": 90.0})
        assert response.status_code == 404

    def test_partially_updates_surface(self, client, property_id):
        client.put(f"/properties/{property_id}/surface", json={"living_area": 80.5, "plot_area": 200.0})
        response = client.patch(f"/properties/{property_id}/surface", json={"living_area": 90.0})
        assert response.status_code == 200
        assert response.json()["living_area"] == 90.0
        assert response.json()["plot_area"] == 200.0
