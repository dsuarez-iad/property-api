from dataclasses import dataclass
from typing import Optional

from ..exceptions import InvalidEnumValueError
from ..enums.surface_enums import MainSurfaceType
from ..value_objects.property_id import PropertyId


@dataclass
class PropertySurface:
    property_id: PropertyId
    living_area: Optional[float] = None
    constructible_area: Optional[float] = None
    plot_area: Optional[float] = None
    gross_area: Optional[float] = None

    def __post_init__(self) -> None:
        self._validate_areas()

    def _validate_areas(self) -> None:
        for name, value in [
            ("living_area", self.living_area),
            ("constructible_area", self.constructible_area),
            ("plot_area", self.plot_area),
            ("gross_area", self.gross_area),
        ]:
            if value is not None and value < 0:
                raise InvalidEnumValueError(name, str(value))

    @classmethod
    def create(cls, property_id: PropertyId, **kwargs) -> "PropertySurface":
        return cls(property_id=property_id, **kwargs)

    def change(self, **kwargs) -> None:
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._validate_areas()

    @property
    def main_surface_type(self) -> Optional[str]:
        if self.living_area is not None:
            return MainSurfaceType.LIVING_AREA.value
        if self.constructible_area is not None:
            return MainSurfaceType.CONSTRUCTIBLE_AREA.value
        if self.plot_area is not None:
            return MainSurfaceType.PLOT_AREA.value
        if self.gross_area is not None:
            return MainSurfaceType.GROSS_AREA.value
        return None

    @property
    def main_surface(self) -> Optional[float]:
        return self.living_area or self.constructible_area or self.plot_area or self.gross_area
