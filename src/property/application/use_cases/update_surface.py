from dataclasses import dataclass
from typing import Optional

from .._merge import merge
from ...domain.entities.property_surface import PropertySurface
from ...domain.exceptions import SurfaceNotFoundError
from ...domain.repositories.surface_repository import SurfaceRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class UpdateSurfaceRequest:
    property_id: str
    living_area: Optional[float] = None
    constructible_area: Optional[float] = None
    plot_area: Optional[float] = None
    gross_area: Optional[float] = None
    allow_create: bool = True


class UpdateSurface:
    def __init__(self, repo: SurfaceRepository) -> None:
        self._repo = repo

    def execute(self, request: UpdateSurfaceRequest) -> PropertySurface:
        pid = PropertyId(request.property_id)
        existing = self._repo.get_by_property_id(pid)

        if existing is None:
            if not request.allow_create:
                raise SurfaceNotFoundError(request.property_id)
            surface = PropertySurface.create(
                property_id=pid,
                living_area=request.living_area,
                constructible_area=request.constructible_area,
                plot_area=request.plot_area,
                gross_area=request.gross_area,
            )
        else:
            is_replace = request.allow_create
            existing.change(
                living_area=merge(request.living_area, existing.living_area, is_replace=is_replace),
                constructible_area=merge(request.constructible_area, existing.constructible_area, is_replace=is_replace),
                plot_area=merge(request.plot_area, existing.plot_area, is_replace=is_replace),
                gross_area=merge(request.gross_area, existing.gross_area, is_replace=is_replace),
            )
            surface = existing

        self._repo.save(surface)
        return surface
