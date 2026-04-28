from decimal import Decimal

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from property.adapters.repositories.in_memory_property_repository import InMemoryPropertyRepository
from property.adapters.repositories.in_memory_transaction_repository import InMemoryTransactionRepository
from property.application.use_cases.mark_property_as_on_promise import (
    MarkPropertyAsOnPromise,
    MarkPropertyAsOnPromiseRequest,
)
from property.application.use_cases.mark_property_as_sold import (
    MarkPropertyAsSold,
    MarkPropertyAsSoldRequest,
)
from property.application.use_cases.place_property_on_mandate import (
    PlacePropertyOnMandate,
    PlacePropertyOnMandateRequest,
)
from property.application.use_cases.revert_property_to_on_mandate import (
    RevertPropertyToOnMandate,
    RevertPropertyToOnMandateRequest,
)
from property.application.use_cases.revert_property_to_on_promise import (
    RevertPropertyToOnPromise,
    RevertPropertyToOnPromiseRequest,
)
from property.domain.entities.property import Property
from property.domain.entities.transaction import Transaction
from property.domain.enums.real_estate_segment import RealEstateSegment
from property.domain.enums.transaction_status import TransactionStatus
from property.domain.enums.transaction_type import TransactionType
from property.domain.value_objects.mandate import Mandate

scenarios("property_lifecycle.feature")


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def property_repo() -> InMemoryPropertyRepository:
    return InMemoryPropertyRepository()


@pytest.fixture
def transaction_repo() -> InMemoryTransactionRepository:
    return InMemoryTransactionRepository()


@pytest.fixture
def ctx() -> dict:
    return {"raised_error": None}


def _make_discovery_property() -> Property:
    return Property.create(
        concession="PLAYIAD",
        real_estate_segment=RealEstateSegment.RESIDENTIAL,
        transaction_type=TransactionType.SALE,
        property_type="apartment",
        agent_id=1,
    )


# ---------------------------------------------------------------------------
# Given steps
# ---------------------------------------------------------------------------


@given('a property in "discovery" status')
def property_in_discovery(property_repo, ctx):
    prop = _make_discovery_property()
    property_repo.save(prop)
    ctx["property"] = prop


@given('a property in "on-mandate" status')
def property_in_on_mandate(property_repo, ctx):
    prop = _make_discovery_property()
    prop.on_mandate(Mandate.create("M-001", Decimal("300000")))
    property_repo.save(prop)
    ctx["property"] = prop


@given('a property in "on-promise" status with an active transaction')
def property_in_on_promise_with_transaction(property_repo, transaction_repo, ctx):
    prop = _make_discovery_property()
    prop.on_mandate(Mandate.create("M-001", Decimal("300000")))
    prop.mark_as_on_promise()
    tx = Transaction.create(property_id=prop.property_id, sale_price=Decimal("280000"))
    prop.attach_transaction(tx.transaction_id)
    property_repo.save(prop)
    transaction_repo.save(tx)
    ctx["property"] = prop
    ctx["transaction"] = tx


@given('a property in "on-promise" status without a transaction')
def property_in_on_promise_without_transaction(property_repo, ctx):
    prop = _make_discovery_property()
    prop.on_mandate(Mandate.create("M-001", Decimal("300000")))
    prop.mark_as_on_promise()
    property_repo.save(prop)
    ctx["property"] = prop


@given('a property in "sold" status with a validated transaction')
def property_in_sold(property_repo, transaction_repo, ctx):
    prop = _make_discovery_property()
    prop.on_mandate(Mandate.create("M-001", Decimal("300000")))
    prop.mark_as_on_promise()
    tx = Transaction.create(property_id=prop.property_id, sale_price=Decimal("280000"))
    prop.attach_transaction(tx.transaction_id)
    prop.mark_as_sold()
    tx.mark_as_under_agreement_validated()
    property_repo.save(prop)
    transaction_repo.save(tx)
    ctx["property"] = prop
    ctx["transaction"] = tx


# ---------------------------------------------------------------------------
# When steps
# ---------------------------------------------------------------------------


@when(parsers.parse("the agent places the property under mandate with price {price:d}"))
def place_on_mandate(property_repo, ctx, price):
    use_case = PlacePropertyOnMandate(property_repo)
    ctx["result"] = use_case.execute(
        PlacePropertyOnMandateRequest(
            property_id=str(ctx["property"].property_id),
            mandate_number="M-001",
            official_price=Decimal(str(price)),
        )
    )


@when(parsers.parse("the agent marks the property as on-promise with sale price {price:d}"))
def mark_as_on_promise(property_repo, transaction_repo, ctx, price):
    use_case = MarkPropertyAsOnPromise(property_repo, transaction_repo)
    ctx["result"] = use_case.execute(
        MarkPropertyAsOnPromiseRequest(
            property_id=str(ctx["property"].property_id),
            sale_price=Decimal(str(price)),
        )
    )


@when(parsers.parse("the agent tries to mark the property as on-promise with sale price {price:d}"))
def try_mark_as_on_promise(property_repo, transaction_repo, ctx, price):
    use_case = MarkPropertyAsOnPromise(property_repo, transaction_repo)
    try:
        use_case.execute(
            MarkPropertyAsOnPromiseRequest(
                property_id=str(ctx["property"].property_id),
                sale_price=Decimal(str(price)),
            )
        )
    except Exception as e:
        ctx["raised_error"] = e


@when("the agent marks the property as sold")
def mark_as_sold(property_repo, transaction_repo, ctx):
    use_case = MarkPropertyAsSold(property_repo, transaction_repo)
    ctx["result"] = use_case.execute(
        MarkPropertyAsSoldRequest(property_id=str(ctx["property"].property_id))
    )


@when("the agent tries to mark the property as sold")
def try_mark_as_sold(property_repo, transaction_repo, ctx):
    use_case = MarkPropertyAsSold(property_repo, transaction_repo)
    try:
        use_case.execute(
            MarkPropertyAsSoldRequest(property_id=str(ctx["property"].property_id))
        )
    except Exception as e:
        ctx["raised_error"] = e


@when("the agent reverts the property to on-promise")
def revert_to_on_promise(property_repo, transaction_repo, ctx):
    use_case = RevertPropertyToOnPromise(property_repo, transaction_repo)
    ctx["result"] = use_case.execute(
        RevertPropertyToOnPromiseRequest(property_id=str(ctx["property"].property_id))
    )


@when("the agent reverts the property to on-mandate")
def revert_to_on_mandate(property_repo, transaction_repo, ctx):
    use_case = RevertPropertyToOnMandate(property_repo, transaction_repo)
    ctx["result"] = use_case.execute(
        RevertPropertyToOnMandateRequest(property_id=str(ctx["property"].property_id))
    )


# ---------------------------------------------------------------------------
# Then steps
# ---------------------------------------------------------------------------


@then(parsers.parse('the property status is "{expected_status}"'))
def check_property_status(ctx, expected_status):
    assert ctx["result"].status == expected_status


@then(parsers.parse("the mandate is recorded with official price {price:d}"))
def check_mandate_price(ctx, price):
    assert ctx["result"].official_price == Decimal(str(price))


@then('a transaction is created with status "created"')
def check_transaction_created(transaction_repo):
    transactions = transaction_repo.all()
    assert len(transactions) == 1
    assert transactions[0].status == TransactionStatus.CREATED


@then(parsers.parse("the transaction sale price is {price:d}"))
def check_transaction_price(transaction_repo, price):
    transactions = transaction_repo.all()
    assert transactions[0].sale_price == Decimal(str(price))


@then(parsers.parse('an "{error_class}" is raised'))
def check_error_raised(ctx, error_class):
    assert ctx["raised_error"] is not None, "Expected an error but none was raised"
    assert type(ctx["raised_error"]).__name__ == error_class


@then(parsers.parse('a "{error_class}" is raised'))
def check_domain_error_raised(ctx, error_class):
    assert ctx["raised_error"] is not None, "Expected an error but none was raised"
    assert type(ctx["raised_error"]).__name__ == error_class


@then(parsers.parse('the property status remains "{expected_status}"'))
def check_property_status_unchanged(property_repo, ctx, expected_status):
    prop = property_repo.get_including_deleted(ctx["property"].property_id)
    assert prop.status.value == expected_status


@then("the transaction is canceled")
def check_transaction_canceled(transaction_repo):
    transactions = transaction_repo.all()
    assert any(tx.status == TransactionStatus.CANCELED for tx in transactions)
