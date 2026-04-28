from dataclasses import dataclass
from typing import Optional

from .._merge import merge
from ...domain.entities.property_annexe_area import PropertyAnnexeArea
from ...domain.exceptions import AnnexeAreaNotFoundError
from ...domain.repositories.annexe_area_repository import AnnexeAreaRepository
from ...domain.value_objects.annexe_area_id import AnnexeAreaId
from ...domain.value_objects.property_id import PropertyId


@dataclass
class UpdateAnnexeAreaRequest:
    property_id: str
    annexe_area_id: str
    annexe_area_type: Optional[str] = None
    denomination: Optional[str] = None
    surface_area: Optional[float] = None
    overall_condition: Optional[str] = None
    description: Optional[str] = None
    exposures: Optional[list] = None
    equipments: Optional[list] = None
    allow_create: bool = True


class UpdateAnnexeArea:
    def __init__(self, repo: AnnexeAreaRepository) -> None:
        self._repo = repo

    def execute(self, request: UpdateAnnexeAreaRequest) -> PropertyAnnexeArea:
        aid = AnnexeAreaId(request.annexe_area_id)
        existing = self._repo.get(aid)

        if existing is None:
            if not request.allow_create:
                raise AnnexeAreaNotFoundError(request.annexe_area_id)
            area = PropertyAnnexeArea.add(
                annexe_area_id=aid,
                property_id=PropertyId(request.property_id),
                annexe_area_type=request.annexe_area_type,
                denomination=request.denomination,
                surface_area=request.surface_area,
                overall_condition=request.overall_condition,
                description=request.description,
                exposures=request.exposures,
                equipments=request.equipments,
            )
        else:
            is_replace = request.allow_create
            existing.change(
                annexe_area_type=merge(request.annexe_area_type, existing.annexe_area_type, is_replace=is_replace),
                denomination=merge(request.denomination, existing.denomination, is_replace=is_replace),
                surface_area=merge(request.surface_area, existing.surface_area, is_replace=is_replace),
                overall_condition=merge(request.overall_condition, existing.overall_condition, is_replace=is_replace),
                description=merge(request.description, existing.description, is_replace=is_replace),
                exposures=merge(request.exposures, existing.exposures, is_replace=is_replace),
                equipments=merge(request.equipments, existing.equipments, is_replace=is_replace),
            )
            area = existing

        self._repo.save(area)
        return area
