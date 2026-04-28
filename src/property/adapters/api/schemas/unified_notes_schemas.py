from typing import Optional

from pydantic import BaseModel


class UnifiedNotesRequest(BaseModel):
    content: Optional[str] = None


class UnifiedNotesResponse(BaseModel):
    property_id: str
    content: Optional[str] = None
