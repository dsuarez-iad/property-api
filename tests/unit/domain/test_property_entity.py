import pytest
from decimal import Decimal

from property.domain.entities.property import Property
from property.domain.enums.property_status import PropertyStatus
from property.domain.enums.real_estate_segment import RealEstateSegment
from property.domain.enums.transaction_type import TransactionType
from property.domain.exceptions import InvalidStatusTransitionError
from property.domain.value_objects.mandate import Mandate
from property.domain.value_objects.transaction_id import TransactionId


def make_property() -> Property:
    return Property.create(
        concession="PLAYIAD",
        real_estate_segment=RealEstateSegment.RESIDENTIAL,
        transaction_type=TransactionType.SALE,
        property_type="apartment",
        agent_id=1,
    )


def make_mandate() -> Mandate:
    return Mandate.create(mandate_number="M-001", official_price=Decimal("300000"))


class TestPropertyCreation:
    def test_new_property_starts_in_discovery_status(self):
        prop = make_property()
        assert prop.status == PropertyStatus.DISCOVERY

    def test_new_property_has_a_generated_id(self):
        prop = make_property()
        assert prop.property_id is not None

    def test_two_properties_have_different_ids(self):
        assert make_property().property_id != make_property().property_id


class TestPlaceOnMandate:
    def test_transitions_to_on_mandate_from_discovery(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        assert prop.status == PropertyStatus.ON_MANDATE

    def test_records_the_mandate(self):
        prop = make_property()
        mandate = make_mandate()
        prop.on_mandate(mandate)
        assert prop.mandate == mandate

    def test_cannot_place_on_mandate_if_already_on_mandate(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        with pytest.raises(InvalidStatusTransitionError):
            prop.on_mandate(make_mandate())

    def test_cannot_place_on_mandate_if_on_promise(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        prop.mark_as_on_promise()
        with pytest.raises(InvalidStatusTransitionError):
            prop.on_mandate(make_mandate())


class TestMarkAsOnPromise:
    def test_transitions_to_on_promise_from_on_mandate(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        prop.mark_as_on_promise()
        assert prop.status == PropertyStatus.ON_PROMISE

    def test_cannot_mark_discovery_property_as_on_promise(self):
        prop = make_property()
        with pytest.raises(InvalidStatusTransitionError):
            prop.mark_as_on_promise()

    def test_cannot_mark_sold_property_as_on_promise(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        prop.mark_as_on_promise()
        prop.mark_as_sold()
        with pytest.raises(InvalidStatusTransitionError):
            prop.mark_as_on_promise()


class TestMarkAsSold:
    def test_transitions_to_sold_from_on_promise(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        prop.mark_as_on_promise()
        prop.mark_as_sold()
        assert prop.status == PropertyStatus.SOLD

    def test_cannot_sell_from_discovery(self):
        prop = make_property()
        with pytest.raises(InvalidStatusTransitionError):
            prop.mark_as_sold()

    def test_cannot_sell_from_on_mandate(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        with pytest.raises(InvalidStatusTransitionError):
            prop.mark_as_sold()


class TestRevertToOnPromise:
    def test_reverts_sold_property_to_on_promise(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        prop.mark_as_on_promise()
        prop.mark_as_sold()
        prop.revert_to_on_promise()
        assert prop.status == PropertyStatus.ON_PROMISE

    def test_cannot_revert_on_mandate_to_on_promise(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        with pytest.raises(InvalidStatusTransitionError):
            prop.revert_to_on_promise()

    def test_cannot_revert_discovery_to_on_promise(self):
        prop = make_property()
        with pytest.raises(InvalidStatusTransitionError):
            prop.revert_to_on_promise()


class TestRevertToOnMandate:
    def test_reverts_on_promise_property_to_on_mandate(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        prop.mark_as_on_promise()
        prop.revert_to_on_mandate()
        assert prop.status == PropertyStatus.ON_MANDATE

    def test_clears_transaction_id_on_revert(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        prop.mark_as_on_promise()
        prop.attach_transaction(TransactionId.generate())
        prop.revert_to_on_mandate()
        assert prop.transaction_id is None

    def test_cannot_revert_sold_property_to_on_mandate(self):
        prop = make_property()
        prop.on_mandate(make_mandate())
        prop.mark_as_on_promise()
        prop.mark_as_sold()
        with pytest.raises(InvalidStatusTransitionError):
            prop.revert_to_on_mandate()

    def test_cannot_revert_discovery_to_on_mandate(self):
        prop = make_property()
        with pytest.raises(InvalidStatusTransitionError):
            prop.revert_to_on_mandate()


class TestPropertyDelete:
    def test_soft_deletes_a_property(self):
        prop = make_property()
        prop.delete()
        assert prop.deleted_at is not None
