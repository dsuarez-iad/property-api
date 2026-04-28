from dataclasses import dataclass
from typing import Optional

from .._merge import merge
from ...domain.entities.property_overall_information import PropertyOverallInformation
from ...domain.exceptions import OverallInformationNotFoundError
from ...domain.repositories.overall_information_repository import OverallInformationRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class UpdateOverallInformationRequest:
    property_id: str
    administrative_reference: Optional[str] = None
    description: Optional[str] = None
    taxes: Optional[float] = None
    charges: Optional[float] = None
    construction_year: Optional[int] = None
    joint_ownership_sides: Optional[bool] = None
    easement: Optional[bool] = None
    exposures: Optional[list] = None
    stories: Optional[int] = None
    has_single_storey: Optional[bool] = None
    level_in_building: Optional[int] = None
    building_levels_count: Optional[int] = None
    number_of_apartments: Optional[int] = None
    number_of_possible_constructions: Optional[int] = None
    rooms_count: Optional[int] = None
    overall_condition: Optional[str] = None
    allow_create: bool = True


class UpdateOverallInformation:
    def __init__(self, repo: OverallInformationRepository) -> None:
        self._repo = repo

    def execute(self, request: UpdateOverallInformationRequest) -> PropertyOverallInformation:
        pid = PropertyId(request.property_id)
        existing = self._repo.get_by_property_id(pid)

        fields = [
            "administrative_reference", "description", "taxes", "charges",
            "construction_year", "joint_ownership_sides", "easement", "exposures",
            "stories", "has_single_storey", "level_in_building", "building_levels_count",
            "number_of_apartments", "number_of_possible_constructions", "rooms_count", "overall_condition",
        ]

        if existing is None:
            if not request.allow_create:
                raise OverallInformationNotFoundError(request.property_id)
            kwargs = {f: getattr(request, f) for f in fields}
            info = PropertyOverallInformation.create(property_id=pid, **kwargs)
        else:
            is_replace = request.allow_create
            kwargs = {f: merge(getattr(request, f), getattr(existing, f), is_replace=is_replace) for f in fields}
            existing.change(**kwargs)
            info = existing

        self._repo.save(info)
        return info
