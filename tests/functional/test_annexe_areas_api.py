import pytest
from fastapi.testclient import TestClient

from property.adapters.repositories.in_memory_annexe_area_repository import InMemoryAnnexeAreaRepository
from property.domain.value_objects.property_id import PropertyId
from property.frameworks.fastapi import dependencies
from property.frameworks.fastapi.app import app

VALID_PAYLOAD = {
    "annexe_area_type": "terrace",
    "denomination": "Main terrace",
    "surface_area": 30.0,
}


@pytest.fixture(autouse=True)
def reset_repositories():
    dependencies._annexe_area_repo = InMemoryAnnexeAreaRepository()
    yield


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def property_id():
    return str(PropertyId.generate())


@pytest.fixture
def area_id():
    from property.domain.value_objects.annexe_area_id import AnnexeAreaId
    return str(AnnexeAreaId.generate())


class TestListAnnexeAreas:
    def test_returns_empty_list_initially(self, client, property_id):
        response = client.get(f"/properties/{property_id}/annexe-areas")
        assert response.status_code == 200
        assert response.json() == []


class TestPutAnnexeArea:
    def test_creates_annexe_area_with_200(self, client, property_id, area_id):
        response = client.put(f"/properties/{property_id}/annexe-areas/{area_id}", json=VALID_PAYLOAD)
        assert response.status_code == 200
        assert response.json()["annexe_area_type"] == "terrace"
        assert response.json()["annexe_area_id"] == area_id

    def test_replaces_existing(self, client, property_id, area_id):
        client.put(f"/properties/{property_id}/annexe-areas/{area_id}", json=VALID_PAYLOAD)
        response = client.put(f"/properties/{property_id}/annexe-areas/{area_id}", json={
            "annexe_area_type": "garden",
            "surface_area": 150.0,
        })
        assert response.json()["annexe_area_type"] == "garden"

    def test_returns_422_for_invalid_type(self, client, property_id, area_id):
        response = client.put(f"/properties/{property_id}/annexe-areas/{area_id}", json={
            "annexe_area_type": "not-valid",
        })
        assert response.status_code == 422


class TestPatchAnnexeArea:
    def test_partially_updates_denomination(self, client, property_id, area_id):
        client.put(f"/properties/{property_id}/annexe-areas/{area_id}", json=VALID_PAYLOAD)
        response = client.patch(f"/properties/{property_id}/annexe-areas/{area_id}", json={
            "denomination": "Updated terrace",
        })
        assert response.status_code == 200
        assert response.json()["denomination"] == "Updated terrace"
        assert response.json()["annexe_area_type"] == "terrace"

    def test_returns_404_when_not_found(self, client, property_id, area_id):
        response = client.patch(f"/properties/{property_id}/annexe-areas/{area_id}", json={"denomination": "Test"})
        assert response.status_code == 404
