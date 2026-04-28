from typing import Optional

from pydantic import BaseModel, field_validator


class SurfaceRequest(BaseModel):
    living_area: Optional[float] = None
    constructible_area: Optional[float] = None
    plot_area: Optional[float] = None
    gross_area: Optional[float] = None

    @field_validator("living_area", "constructible_area", "plot_area", "gross_area", mode="before")
    @classmethod
    def must_be_non_negative(cls, v):
        if v is not None and v < 0:
            raise ValueError("Surface area must be non-negative")
        return v


class SurfaceResponse(BaseModel):
    property_id: str
    living_area: Optional[float] = None
    constructible_area: Optional[float] = None
    plot_area: Optional[float] = None
    gross_area: Optional[float] = None
    main_surface_type: Optional[str] = None
    main_surface: Optional[float] = None
