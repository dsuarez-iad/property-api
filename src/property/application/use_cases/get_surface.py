from dataclasses import dataclass
from typing import Optional

from ...domain.entities.property_surface import PropertySurface
from ...domain.repositories.surface_repository import SurfaceRepository
from ...domain.value_objects.property_id import PropertyId


@dataclass
class GetSurfaceRequest:
    property_id: str


class GetSurface:
    def __init__(self, repo: SurfaceRepository) -> None:
        self._repo = repo

    def execute(self, request: GetSurfaceRequest) -> Optional[PropertySurface]:
        return self._repo.get_by_property_id(PropertyId(request.property_id))
