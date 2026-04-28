from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from ..enums.property_status import PropertyStatus
from ..enums.real_estate_segment import RealEstateSegment
from ..enums.transaction_type import TransactionType
from ..exceptions import InvalidStatusTransitionError
from ..value_objects.location import Location
from ..value_objects.mandate import Mandate
from ..value_objects.property_id import PropertyId
from ..value_objects.transaction_id import TransactionId


@dataclass
class Property:
    property_id: PropertyId
    concession: str
    real_estate_segment: RealEstateSegment
    transaction_type: TransactionType
    property_type: str
    agent_id: int
    status: PropertyStatus
    created_at: datetime
    seller_ids: list[str] = field(default_factory=list)
    location: Optional[Location] = None
    mandate: Optional[Mandate] = None
    transaction_id: Optional[TransactionId] = None
    deleted_at: Optional[datetime] = None
    is_prestige: bool = False

    @classmethod
    def create(
        cls,
        concession: str,
        real_estate_segment: RealEstateSegment,
        transaction_type: TransactionType,
        property_type: str,
        agent_id: int,
        location: Optional[Location] = None,
    ) -> "Property":
        return cls(
            property_id=PropertyId.generate(),
            concession=concession,
            real_estate_segment=real_estate_segment,
            transaction_type=transaction_type,
            property_type=property_type,
            agent_id=agent_id,
            status=PropertyStatus.DISCOVERY,
            created_at=datetime.now(),
            location=location,
        )

    def on_mandate(self, mandate: Mandate) -> None:
        self._assert_status(PropertyStatus.DISCOVERY, target=PropertyStatus.ON_MANDATE)
        self.mandate = mandate
        self.status = PropertyStatus.ON_MANDATE

    def mark_as_on_promise(self) -> None:
        self._assert_status(PropertyStatus.ON_MANDATE, target=PropertyStatus.ON_PROMISE)
        self.status = PropertyStatus.ON_PROMISE

    def mark_as_sold(self) -> None:
        self._assert_status(PropertyStatus.ON_PROMISE, target=PropertyStatus.SOLD)
        self.status = PropertyStatus.SOLD

    def revert_to_on_promise(self) -> None:
        self._assert_status(PropertyStatus.SOLD, target=PropertyStatus.ON_PROMISE)
        self.status = PropertyStatus.ON_PROMISE

    def revert_to_on_mandate(self) -> None:
        self._assert_status(PropertyStatus.ON_PROMISE, target=PropertyStatus.ON_MANDATE)
        self.status = PropertyStatus.ON_MANDATE
        self.transaction_id = None

    def archive(self) -> None:
        self.status = PropertyStatus.ARCHIVED

    def delete(self) -> None:
        self.deleted_at = datetime.now()

    def attach_transaction(self, transaction_id: TransactionId) -> None:
        self.transaction_id = transaction_id

    def update_location(self, location: Location) -> None:
        self.location = location

    def update_sellers(self, seller_ids: list[str]) -> None:
        self.seller_ids = seller_ids

    def change_prestige(self, is_prestige: bool) -> None:
        self.is_prestige = is_prestige

    def _assert_status(self, expected: PropertyStatus, target: PropertyStatus) -> None:
        if self.status != expected:
            raise InvalidStatusTransitionError(self.status.value, target.value)
