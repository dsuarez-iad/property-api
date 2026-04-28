from typing import Optional

from pydantic import BaseModel

from ....domain.enums.annexe_area_enums import AnnexeAreaEquipment, AnnexeAreaOverallCondition, AnnexeAreaType
from ....domain.enums.overall_information_enums import Exposure


class AnnexeAreaRequest(BaseModel):
    annexe_area_type: AnnexeAreaType
    denomination: Optional[str] = None
    surface_area: Optional[float] = None
    overall_condition: Optional[AnnexeAreaOverallCondition] = None
    description: Optional[str] = None
    exposures: Optional[list[Exposure]] = None
    equipments: Optional[list[AnnexeAreaEquipment]] = None


class AnnexeAreaPatchRequest(BaseModel):
    denomination: Optional[str] = None
    surface_area: Optional[float] = None
    overall_condition: Optional[AnnexeAreaOverallCondition] = None
    description: Optional[str] = None
    exposures: Optional[list[Exposure]] = None
    equipments: Optional[list[AnnexeAreaEquipment]] = None


class AnnexeAreaResponse(BaseModel):
    annexe_area_id: str
    property_id: str
    annexe_area_type: str
    denomination: Optional[str] = None
    surface_area: Optional[float] = None
    overall_condition: Optional[str] = None
    description: Optional[str] = None
    exposures: Optional[list[str]] = None
    equipments: Optional[list[str]] = None
