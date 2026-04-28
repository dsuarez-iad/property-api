from fastapi import APIRouter, Depends, HTTPException

from ....application.use_cases.get_unified_notes import GetUnifiedNotes, GetUnifiedNotesRequest
from ....application.use_cases.update_unified_notes import UpdateUnifiedNotes, UpdateUnifiedNotesRequest
from ....domain.exceptions import UnifiedNotesNotFoundError
from ....frameworks.fastapi import dependencies
from ..schemas.unified_notes_schemas import UnifiedNotesRequest, UnifiedNotesResponse

router = APIRouter(tags=["unified-notes"])


def _to_response(entity, property_id: str) -> UnifiedNotesResponse:
    if entity is None:
        return UnifiedNotesResponse(property_id=property_id)
    return UnifiedNotesResponse(property_id=str(entity.property_id), content=entity.content)


@router.get("/properties/{property_id}/unified-notes", response_model=UnifiedNotesResponse)
def get_unified_notes(
    property_id: str,
    use_case: GetUnifiedNotes = Depends(dependencies.get_get_unified_notes_use_case),
):
    entity = use_case.execute(GetUnifiedNotesRequest(property_id=property_id))
    return _to_response(entity, property_id)


@router.put("/properties/{property_id}/unified-notes", response_model=UnifiedNotesResponse)
def put_unified_notes(
    property_id: str,
    body: UnifiedNotesRequest,
    use_case: UpdateUnifiedNotes = Depends(dependencies.get_update_unified_notes_use_case),
):
    entity = use_case.execute(UpdateUnifiedNotesRequest(
        property_id=property_id, content=body.content, allow_create=True,
    ))
    return _to_response(entity, property_id)


@router.patch("/properties/{property_id}/unified-notes", response_model=UnifiedNotesResponse)
def patch_unified_notes(
    property_id: str,
    body: UnifiedNotesRequest,
    use_case: UpdateUnifiedNotes = Depends(dependencies.get_update_unified_notes_use_case),
):
    try:
        entity = use_case.execute(UpdateUnifiedNotesRequest(
            property_id=property_id, content=body.content, allow_create=False,
        ))
    except UnifiedNotesNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return _to_response(entity, property_id)
