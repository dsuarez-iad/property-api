from pydantic import BaseModel, Field


class PlaceOnMandateInput(BaseModel):
    mandate_number: str
    official_price: float = Field(gt=0)


class MarkAsOnPromiseInput(BaseModel):
    sale_price: float = Field(gt=0)


class PlaceOnMandateResponse(BaseModel):
    property_id: str
    status: str
    mandate_number: str
    official_price: float


class OnPromiseResponse(BaseModel):
    property_id: str
    status: str
    transaction_id: str
    sale_price: float


class SoldResponse(BaseModel):
    property_id: str
    status: str
    transaction_id: str


class PropertyStatusResponse(BaseModel):
    property_id: str
    status: str
