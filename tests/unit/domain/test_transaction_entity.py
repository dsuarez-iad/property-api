import pytest
from decimal import Decimal

from property.domain.entities.transaction import Transaction
from property.domain.enums.transaction_status import TransactionStatus
from property.domain.exceptions import InvalidStatusTransitionError
from property.domain.value_objects.property_id import PropertyId


def make_transaction() -> Transaction:
    return Transaction.create(
        property_id=PropertyId.generate(),
        sale_price=Decimal("280000"),
    )


class TestTransactionCreation:
    def test_new_transaction_has_created_status(self):
        tx = make_transaction()
        assert tx.status == TransactionStatus.CREATED

    def test_new_transaction_has_a_generated_id(self):
        tx = make_transaction()
        assert tx.transaction_id is not None


class TestUnderAgreementValidation:
    def test_transitions_to_under_agreement_validated_from_created(self):
        tx = make_transaction()
        tx.mark_as_under_agreement_validated()
        assert tx.status == TransactionStatus.UNDER_AGREEMENT_VALIDATED

    def test_tracks_previous_status(self):
        tx = make_transaction()
        tx.mark_as_under_agreement_validated()
        assert tx.previous_status == TransactionStatus.CREATED

    def test_cannot_validate_from_canceled(self):
        tx = make_transaction()
        tx.mark_as_canceled()
        with pytest.raises(InvalidStatusTransitionError):
            tx.mark_as_under_agreement_validated()


class TestMarkAsPaid:
    def test_transitions_to_paid_from_under_agreement_validated(self):
        tx = make_transaction()
        tx.mark_as_under_agreement_validated()
        tx.mark_as_paid()
        assert tx.status == TransactionStatus.PAID

    def test_sets_paid_date(self):
        tx = make_transaction()
        tx.mark_as_under_agreement_validated()
        tx.mark_as_paid()
        assert tx.paid_date is not None

    def test_cannot_mark_as_paid_from_created(self):
        tx = make_transaction()
        with pytest.raises(InvalidStatusTransitionError):
            tx.mark_as_paid()


class TestMarkAsCanceled:
    def test_cancels_from_created(self):
        tx = make_transaction()
        tx.mark_as_canceled()
        assert tx.status == TransactionStatus.CANCELED

    def test_cancels_from_under_agreement_validated(self):
        tx = make_transaction()
        tx.mark_as_under_agreement_validated()
        tx.mark_as_canceled()
        assert tx.status == TransactionStatus.CANCELED

    def test_sets_canceled_date(self):
        tx = make_transaction()
        tx.mark_as_canceled()
        assert tx.canceled_date is not None

    def test_cannot_cancel_a_paid_transaction(self):
        tx = make_transaction()
        tx.mark_as_under_agreement_validated()
        tx.mark_as_paid()
        with pytest.raises(InvalidStatusTransitionError):
            tx.mark_as_canceled()


class TestPriceChange:
    def test_updates_the_sale_price(self):
        tx = make_transaction()
        tx.change_price(Decimal("290000"))
        assert tx.sale_price == Decimal("290000")

    def test_tracks_the_previous_price(self):
        tx = make_transaction()
        original_price = tx.sale_price
        tx.change_price(Decimal("290000"))
        assert tx.previous_sale_price == original_price
