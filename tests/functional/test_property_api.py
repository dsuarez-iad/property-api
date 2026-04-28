from decimal import Decimal

import pytest
from fastapi.testclient import TestClient

from property.adapters.repositories.in_memory_property_repository import InMemoryPropertyRepository
from property.adapters.repositories.in_memory_transaction_repository import InMemoryTransactionRepository
from property.domain.entities.property import Property
from property.domain.enums.real_estate_segment import RealEstateSegment
from property.domain.enums.transaction_type import TransactionType
from property.domain.value_objects.mandate import Mandate
from property.frameworks.fastapi import dependencies
from property.frameworks.fastapi.app import app


@pytest.fixture(autouse=True)
def reset_repositories():
    dependencies._property_repo = InMemoryPropertyRepository()
    dependencies._transaction_repo = InMemoryTransactionRepository()
    yield


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture
def discovery_property() -> Property:
    prop = Property.create(
        concession="PLAYIAD",
        real_estate_segment=RealEstateSegment.RESIDENTIAL,
        transaction_type=TransactionType.SALE,
        property_type="apartment",
        agent_id=1,
    )
    dependencies._property_repo.save(prop)
    return prop


@pytest.fixture
def property_on_mandate(discovery_property) -> Property:
    discovery_property.on_mandate(Mandate.create("M-001", Decimal("300000")))
    dependencies._property_repo.update(discovery_property)
    return discovery_property


class TestPlaceOnMandateEndpoint:
    def test_returns_200_and_on_mandate_status(self, client, discovery_property):
        response = client.post(
            f"/properties/{discovery_property.property_id}/mandate",
            json={"mandate_number": "M-001", "official_price": 300000},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "on-mandate"
        assert data["mandate_number"] == "M-001"
        assert data["official_price"] == 300000.0

    def test_returns_404_for_unknown_property(self, client):
        response = client.post(
            "/properties/00000000-0000-0000-0000-000000000000/mandate",
            json={"mandate_number": "M-001", "official_price": 300000},
        )
        assert response.status_code == 404

    def test_returns_422_for_invalid_transition(self, client, property_on_mandate):
        response = client.post(
            f"/properties/{property_on_mandate.property_id}/mandate",
            json={"mandate_number": "M-002", "official_price": 350000},
        )
        assert response.status_code == 422


class TestMarkAsOnPromiseEndpoint:
    def test_returns_200_and_on_promise_status(self, client, property_on_mandate):
        response = client.post(
            f"/properties/{property_on_mandate.property_id}/promise",
            json={"sale_price": 280000},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "on-promise"
        assert data["sale_price"] == 280000.0
        assert "transaction_id" in data

    def test_returns_404_for_unknown_property(self, client):
        response = client.post(
            "/properties/00000000-0000-0000-0000-000000000000/promise",
            json={"sale_price": 280000},
        )
        assert response.status_code == 404

    def test_returns_422_for_discovery_property(self, client, discovery_property):
        response = client.post(
            f"/properties/{discovery_property.property_id}/promise",
            json={"sale_price": 280000},
        )
        assert response.status_code == 422


class TestMarkAsSoldEndpoint:
    def test_returns_200_and_sold_status(self, client, property_on_mandate):
        client.post(
            f"/properties/{property_on_mandate.property_id}/promise",
            json={"sale_price": 280000},
        )
        response = client.post(f"/properties/{property_on_mandate.property_id}/sold")
        assert response.status_code == 200
        assert response.json()["status"] == "sold"

    def test_returns_422_when_no_transaction_exists(self, client, property_on_mandate):
        property_on_mandate.mark_as_on_promise()
        dependencies._property_repo.update(property_on_mandate)
        response = client.post(f"/properties/{property_on_mandate.property_id}/sold")
        assert response.status_code == 422


class TestRevertEndpoints:
    def test_revert_to_promise_returns_200(self, client, property_on_mandate):
        client.post(
            f"/properties/{property_on_mandate.property_id}/promise",
            json={"sale_price": 280000},
        )
        client.post(f"/properties/{property_on_mandate.property_id}/sold")
        response = client.post(f"/properties/{property_on_mandate.property_id}/revert-to-promise")
        assert response.status_code == 200
        assert response.json()["status"] == "on-promise"

    def test_revert_to_mandate_returns_200(self, client, property_on_mandate):
        client.post(
            f"/properties/{property_on_mandate.property_id}/promise",
            json={"sale_price": 280000},
        )
        response = client.post(f"/properties/{property_on_mandate.property_id}/revert-to-mandate")
        assert response.status_code == 200
        assert response.json()["status"] == "on-mandate"
