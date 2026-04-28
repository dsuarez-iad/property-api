from dataclasses import dataclass
from typing import Optional

from .._merge import merge
from ...domain.entities.property_co_ownership import PropertyCoOwnership
from ...domain.exceptions import CoOwnershipNotFoundError
from ...domain.repositories.co_ownership_repository import CoOwnershipRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class UpdateCoOwnershipRequest:
    property_id: str
    has_co_ownership: Optional[bool] = None
    lots_reference: Optional[list] = None
    proceeding_underway: Optional[bool] = None
    fees: Optional[float] = None
    frequency: Optional[str] = None
    number_of_main_lots: Optional[int] = None
    number_of_other_lots: Optional[int] = None
    total_number_of_main_lots: Optional[int] = None
    total_number_of_other_lots: Optional[int] = None
    allow_create: bool = True


class UpdateCoOwnership:
    def __init__(self, repo: CoOwnershipRepository) -> None:
        self._repo = repo

    def execute(self, request: UpdateCoOwnershipRequest) -> PropertyCoOwnership:
        pid = PropertyId(request.property_id)
        existing = self._repo.get_by_property_id(pid)

        if existing is None:
            if not request.allow_create:
                raise CoOwnershipNotFoundError(request.property_id)
            co_ownership = PropertyCoOwnership.create(
                property_id=pid,
                has_co_ownership=request.has_co_ownership,
                lots_reference=request.lots_reference,
                proceeding_underway=request.proceeding_underway,
                fees=request.fees,
                frequency=request.frequency,
                number_of_main_lots=request.number_of_main_lots,
                number_of_other_lots=request.number_of_other_lots,
                total_number_of_main_lots=request.total_number_of_main_lots,
                total_number_of_other_lots=request.total_number_of_other_lots,
            )
        else:
            is_replace = request.allow_create
            existing.change(
                has_co_ownership=merge(request.has_co_ownership, existing.has_co_ownership, is_replace=is_replace),
                lots_reference=merge(request.lots_reference, existing.lots_reference, is_replace=is_replace),
                proceeding_underway=merge(request.proceeding_underway, existing.proceeding_underway, is_replace=is_replace),
                fees=merge(request.fees, existing.fees, is_replace=is_replace),
                frequency=merge(request.frequency, existing.frequency, is_replace=is_replace),
                number_of_main_lots=merge(request.number_of_main_lots, existing.number_of_main_lots, is_replace=is_replace),
                number_of_other_lots=merge(request.number_of_other_lots, existing.number_of_other_lots, is_replace=is_replace),
                total_number_of_main_lots=merge(request.total_number_of_main_lots, existing.total_number_of_main_lots, is_replace=is_replace),
                total_number_of_other_lots=merge(request.total_number_of_other_lots, existing.total_number_of_other_lots, is_replace=is_replace),
            )
            co_ownership = existing

        self._repo.save(co_ownership)
        return co_ownership
