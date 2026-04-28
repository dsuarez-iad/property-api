import pytest
from fastapi.testclient import TestClient

from property.adapters.repositories.in_memory_room_repository import InMemoryRoomRepository
from property.domain.value_objects.property_id import PropertyId
from property.frameworks.fastapi import dependencies
from property.frameworks.fastapi.app import app

VALID_ROOM_PAYLOAD = {
    "room_type": "bedroom",
    "denomination": "Master bedroom",
    "surface_area": 20.0,
    "flooring": "parquet",
}


@pytest.fixture(autouse=True)
def reset_repositories():
    dependencies._room_repo = InMemoryRoomRepository()
    yield


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def property_id():
    return str(PropertyId.generate())


@pytest.fixture
def room_id(client, property_id):
    resp = client.post(f"/properties/{property_id}/rooms", json=VALID_ROOM_PAYLOAD)
    return resp.json()["room_id"]


class TestListRooms:
    def test_returns_empty_list_initially(self, client, property_id):
        response = client.get(f"/properties/{property_id}/rooms")
        assert response.status_code == 200
        assert response.json() == []

    def test_returns_added_rooms(self, client, property_id):
        client.post(f"/properties/{property_id}/rooms", json=VALID_ROOM_PAYLOAD)
        client.post(f"/properties/{property_id}/rooms", json={**VALID_ROOM_PAYLOAD, "room_type": "kitchen"})
        response = client.get(f"/properties/{property_id}/rooms")
        assert len(response.json()) == 2


class TestAddRoom:
    def test_creates_room_with_201(self, client, property_id):
        response = client.post(f"/properties/{property_id}/rooms", json=VALID_ROOM_PAYLOAD)
        assert response.status_code == 201
        assert response.json()["room_type"] == "bedroom"
        assert response.json()["room_id"] is not None

    def test_returns_422_for_invalid_room_type(self, client, property_id):
        response = client.post(f"/properties/{property_id}/rooms", json={**VALID_ROOM_PAYLOAD, "room_type": "invalid"})
        assert response.status_code == 422


class TestGetRoom:
    def test_returns_404_when_not_found(self, client, property_id):
        response = client.get(f"/properties/{property_id}/rooms/non-existent-id")
        assert response.status_code == 404

    def test_returns_room_by_id(self, client, property_id, room_id):
        response = client.get(f"/properties/{property_id}/rooms/{room_id}")
        assert response.status_code == 200
        assert response.json()["room_id"] == room_id


class TestPutRoom:
    def test_updates_room_fully(self, client, property_id, room_id):
        response = client.put(f"/properties/{property_id}/rooms/{room_id}", json={
            "room_type": "bathroom",
            "denomination": "En-suite",
        })
        assert response.status_code == 200
        assert response.json()["room_type"] == "bathroom"
        assert response.json()["surface_area"] is None

    def test_returns_404_when_room_not_found(self, client, property_id):
        response = client.put(f"/properties/{property_id}/rooms/not-found", json=VALID_ROOM_PAYLOAD)
        assert response.status_code == 404


class TestPatchRoom:
    def test_partially_updates_room(self, client, property_id, room_id):
        response = client.patch(f"/properties/{property_id}/rooms/{room_id}", json={"denomination": "Updated"})
        assert response.status_code == 200
        assert response.json()["denomination"] == "Updated"
        assert response.json()["room_type"] == "bedroom"


class TestDeleteRoom:
    def test_deletes_room_with_204(self, client, property_id, room_id):
        response = client.delete(f"/properties/{property_id}/rooms/{room_id}")
        assert response.status_code == 204
        assert client.get(f"/properties/{property_id}/rooms/{room_id}").status_code == 404

    def test_returns_404_when_not_found(self, client, property_id):
        response = client.delete(f"/properties/{property_id}/rooms/non-existent")
        assert response.status_code == 404
