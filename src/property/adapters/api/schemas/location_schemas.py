from typing import Optional

from pydantic import BaseModel, Field


class ReplaceLocationInput(BaseModel):
    street_name: str = Field(min_length=1)
    postal_code: str = Field(min_length=1)
    city: str = Field(min_length=1)
    country: str = Field(min_length=1)
    country_code: str = Field(min_length=1)
    street_number: Optional[str] = None
    street_complement: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    state: Optional[str] = None
    locality: Optional[str] = None
    sub_locality: Optional[str] = None
    sub_region: Optional[str] = None
    formatted_address: Optional[str] = None
    origin: Optional[str] = None
    precision: Optional[str] = None


class PatchLocationInput(BaseModel):
    street_name: Optional[str] = None
    postal_code: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    country_code: Optional[str] = None
    street_number: Optional[str] = None
    street_complement: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    state: Optional[str] = None
    locality: Optional[str] = None
    sub_locality: Optional[str] = None
    sub_region: Optional[str] = None
    formatted_address: Optional[str] = None
    origin: Optional[str] = None
    precision: Optional[str] = None


class LocationResponse(BaseModel):
    property_id: str
    street_name: str
    postal_code: str
    city: str
    country: str
    country_code: str
    street_number: Optional[str] = None
    street_complement: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    state: Optional[str] = None
    locality: Optional[str] = None
    sub_locality: Optional[str] = None
    sub_region: Optional[str] = None
    formatted_address: Optional[str] = None
    origin: Optional[str] = None
    precision: Optional[str] = None
    administrative_areas: list[dict] = []
