from dataclasses import dataclass
from typing import Optional

from .._merge import merge, merge_list
from ...domain.entities.property_viability import PropertyViability
from ...domain.exceptions import ViabilityNotFoundError
from ...domain.repositories.viability_repository import ViabilityRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class UpdateViabilityRequest:
    property_id: str
    trucks_access_required: Optional[bool] = None
    to_be_removed: Optional[list] = None
    to_be_expected: Optional[list] = None
    existing_networks: Optional[list] = None
    connected_plot: Optional[list] = None
    allow_create: bool = True


class UpdateViability:
    def __init__(self, repo: ViabilityRepository) -> None:
        self._repo = repo

    def execute(self, request: UpdateViabilityRequest) -> PropertyViability:
        pid = PropertyId(request.property_id)
        existing = self._repo.get_by_property_id(pid)

        if existing is None:
            if not request.allow_create:
                raise ViabilityNotFoundError(request.property_id)
            viability = PropertyViability.create(
                property_id=pid,
                trucks_access_required=request.trucks_access_required,
                to_be_removed=request.to_be_removed or [],
                to_be_expected=request.to_be_expected or [],
                existing_networks=request.existing_networks or [],
                connected_plot=request.connected_plot or [],
            )
        else:
            is_replace = request.allow_create
            existing.change(
                trucks_access_required=merge(request.trucks_access_required, existing.trucks_access_required, is_replace=is_replace),
                to_be_removed=merge_list(request.to_be_removed, existing.to_be_removed, is_replace=is_replace),
                to_be_expected=merge_list(request.to_be_expected, existing.to_be_expected, is_replace=is_replace),
                existing_networks=merge_list(request.existing_networks, existing.existing_networks, is_replace=is_replace),
                connected_plot=merge_list(request.connected_plot, existing.connected_plot, is_replace=is_replace),
            )
            viability = existing

        self._repo.save(viability)
        return viability
