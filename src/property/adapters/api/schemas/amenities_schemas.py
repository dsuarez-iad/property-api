from typing import Optional

from pydantic import BaseModel

from ....domain.enums.amenities_enums import (
    ComfortFeature,
    HeatingDistribution,
    HeatingPowerSupply,
    HeatingSystem,
    SecurityFeature,
)


class AmenitiesRequest(BaseModel):
    residence: Optional[bool] = None
    closed_residence: Optional[bool] = None
    security: Optional[list[SecurityFeature]] = None
    heating_system: Optional[list[HeatingSystem]] = None
    heating_distribution: Optional[list[HeatingDistribution]] = None
    heating_power_supply: Optional[list[HeatingPowerSupply]] = None
    comfort: Optional[list[ComfortFeature]] = None


class AmenitiesResponse(BaseModel):
    property_id: str
    residence: Optional[bool] = None
    closed_residence: Optional[bool] = None
    security: list[str] = []
    heating_system: list[str] = []
    heating_distribution: list[str] = []
    heating_power_supply: list[str] = []
    comfort: list[str] = []
