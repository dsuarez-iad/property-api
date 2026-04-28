from typing import Optional

from pydantic import BaseModel

from ....domain.enums.viability_enums import ConnectedPlot, ExistingNetwork, ToBeExpected, ToBeRemoved


class ViabilityRequest(BaseModel):
    trucks_access_required: Optional[bool] = None
    to_be_removed: Optional[list[ToBeRemoved]] = None
    to_be_expected: Optional[list[ToBeExpected]] = None
    existing_networks: Optional[list[ExistingNetwork]] = None
    connected_plot: Optional[list[ConnectedPlot]] = None


class ViabilityResponse(BaseModel):
    property_id: str
    trucks_access_required: Optional[bool] = None
    to_be_removed: list[str] = []
    to_be_expected: list[str] = []
    existing_networks: list[str] = []
    connected_plot: list[str] = []
