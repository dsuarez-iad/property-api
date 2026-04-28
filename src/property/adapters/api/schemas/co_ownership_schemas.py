from typing import Optional

from pydantic import BaseModel

from ....domain.enums.co_ownership_enums import CoOwnershipFrequency


class CoOwnershipRequest(BaseModel):
    has_co_ownership: Optional[bool] = None
    lots_reference: Optional[list[str]] = None
    proceeding_underway: Optional[bool] = None
    fees: Optional[float] = None
    frequency: Optional[CoOwnershipFrequency] = None
    number_of_main_lots: Optional[int] = None
    number_of_other_lots: Optional[int] = None
    total_number_of_main_lots: Optional[int] = None
    total_number_of_other_lots: Optional[int] = None


class CoOwnershipResponse(BaseModel):
    property_id: str
    has_co_ownership: Optional[bool] = None
    lots_reference: Optional[list[str]] = None
    proceeding_underway: Optional[bool] = None
    fees: Optional[float] = None
    frequency: Optional[str] = None
    number_of_main_lots: Optional[int] = None
    number_of_other_lots: Optional[int] = None
    total_number_of_main_lots: Optional[int] = None
    total_number_of_other_lots: Optional[int] = None
