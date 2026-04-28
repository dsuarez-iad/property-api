import pytest
from decimal import Decimal

from property.adapters.repositories.in_memory_property_repository import InMemoryPropertyRepository
from property.adapters.repositories.in_memory_transaction_repository import InMemoryTransactionRepository
from property.application.use_cases.mark_property_as_on_promise import (
    MarkPropertyAsOnPromise,
    MarkPropertyAsOnPromiseRequest,
)
from property.domain.entities.property import Property
from property.domain.enums.property_status import PropertyStatus
from property.domain.enums.real_estate_segment import RealEstateSegment
from property.domain.enums.transaction_status import TransactionStatus
from property.domain.enums.transaction_type import TransactionType
from property.domain.exceptions import InvalidStatusTransitionError, PropertyNotFoundError
from property.domain.value_objects.mandate import Mandate


@pytest.fixture
def property_repo() -> InMemoryPropertyRepository:
    return InMemoryPropertyRepository()


@pytest.fixture
def transaction_repo() -> InMemoryTransactionRepository:
    return InMemoryTransactionRepository()


@pytest.fixture
def use_case(property_repo, transaction_repo) -> MarkPropertyAsOnPromise:
    return MarkPropertyAsOnPromise(property_repo, transaction_repo)


@pytest.fixture
def property_on_mandate(property_repo) -> Property:
    prop = Property.create(
        concession="PLAYIAD",
        real_estate_segment=RealEstateSegment.RESIDENTIAL,
        transaction_type=TransactionType.SALE,
        property_type="apartment",
        agent_id=1,
    )
    prop.on_mandate(Mandate.create("M-001", Decimal("300000")))
    property_repo.save(prop)
    return prop


class TestMarkPropertyAsOnPromise:
    def test_transitions_property_to_on_promise(self, use_case, property_on_mandate, property_repo):
        use_case.execute(MarkPropertyAsOnPromiseRequest(
            property_id=str(property_on_mandate.property_id),
            sale_price=Decimal("280000"),
        ))
        updated = property_repo.get(property_on_mandate.property_id)
        assert updated.status == PropertyStatus.ON_PROMISE

    def test_creates_a_transaction_with_the_correct_price(
        self, use_case, property_on_mandate, transaction_repo
    ):
        use_case.execute(MarkPropertyAsOnPromiseRequest(
            property_id=str(property_on_mandate.property_id),
            sale_price=Decimal("280000"),
        ))
        transactions = transaction_repo.all()
        assert len(transactions) == 1
        assert transactions[0].sale_price == Decimal("280000")
        assert transactions[0].status == TransactionStatus.CREATED

    def test_returns_the_new_transaction_id(self, use_case, property_on_mandate):
        response = use_case.execute(MarkPropertyAsOnPromiseRequest(
            property_id=str(property_on_mandate.property_id),
            sale_price=Decimal("280000"),
        ))
        assert response.transaction_id is not None

    def test_raises_error_if_property_not_found(self, use_case):
        with pytest.raises(PropertyNotFoundError):
            use_case.execute(MarkPropertyAsOnPromiseRequest(
                property_id="00000000-0000-0000-0000-000000000000",
                sale_price=Decimal("280000"),
            ))

    def test_raises_error_if_property_is_not_on_mandate(self, use_case, property_repo):
        discovery_prop = Property.create(
            concession="PLAYIAD",
            real_estate_segment=RealEstateSegment.RESIDENTIAL,
            transaction_type=TransactionType.SALE,
            property_type="apartment",
            agent_id=1,
        )
        property_repo.save(discovery_prop)
        with pytest.raises(InvalidStatusTransitionError):
            use_case.execute(MarkPropertyAsOnPromiseRequest(
                property_id=str(discovery_prop.property_id),
                sale_price=Decimal("280000"),
            ))
