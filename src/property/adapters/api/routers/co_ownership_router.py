from fastapi import APIRouter, Depends, HTTPException

from ....application.use_cases.get_co_ownership import GetCoOwnership, GetCoOwnershipRequest
from ....application.use_cases.update_co_ownership import UpdateCoOwnership, UpdateCoOwnershipRequest
from ....domain.exceptions import CoOwnershipNotFoundError
from ....frameworks.fastapi import dependencies
from ..schemas.co_ownership_schemas import CoOwnershipRequest, CoOwnershipResponse

router = APIRouter(tags=["co-ownership"])


def _to_response(entity, property_id: str) -> CoOwnershipResponse:
    if entity is None:
        return CoOwnershipResponse(property_id=property_id)
    return CoOwnershipResponse(
        property_id=str(entity.property_id),
        has_co_ownership=entity.has_co_ownership,
        lots_reference=entity.lots_reference,
        proceeding_underway=entity.proceeding_underway,
        fees=entity.fees,
        frequency=entity.frequency,
        number_of_main_lots=entity.number_of_main_lots,
        number_of_other_lots=entity.number_of_other_lots,
        total_number_of_main_lots=entity.total_number_of_main_lots,
        total_number_of_other_lots=entity.total_number_of_other_lots,
    )


@router.get("/properties/{property_id}/coownership", response_model=CoOwnershipResponse)
def get_co_ownership(
    property_id: str,
    use_case: GetCoOwnership = Depends(dependencies.get_get_co_ownership_use_case),
):
    entity = use_case.execute(GetCoOwnershipRequest(property_id=property_id))
    return _to_response(entity, property_id)


@router.put("/properties/{property_id}/coownership", response_model=CoOwnershipResponse)
def put_co_ownership(
    property_id: str,
    body: CoOwnershipRequest,
    use_case: UpdateCoOwnership = Depends(dependencies.get_update_co_ownership_use_case),
):
    entity = use_case.execute(UpdateCoOwnershipRequest(
        property_id=property_id,
        has_co_ownership=body.has_co_ownership,
        lots_reference=body.lots_reference,
        proceeding_underway=body.proceeding_underway,
        fees=body.fees,
        frequency=body.frequency.value if body.frequency else None,
        number_of_main_lots=body.number_of_main_lots,
        number_of_other_lots=body.number_of_other_lots,
        total_number_of_main_lots=body.total_number_of_main_lots,
        total_number_of_other_lots=body.total_number_of_other_lots,
        allow_create=True,
    ))
    return _to_response(entity, property_id)


@router.patch("/properties/{property_id}/coownership", response_model=CoOwnershipResponse)
def patch_co_ownership(
    property_id: str,
    body: CoOwnershipRequest,
    use_case: UpdateCoOwnership = Depends(dependencies.get_update_co_ownership_use_case),
):
    try:
        entity = use_case.execute(UpdateCoOwnershipRequest(
            property_id=property_id,
            has_co_ownership=body.has_co_ownership,
            lots_reference=body.lots_reference,
            proceeding_underway=body.proceeding_underway,
            fees=body.fees,
            frequency=body.frequency.value if body.frequency else None,
            number_of_main_lots=body.number_of_main_lots,
            number_of_other_lots=body.number_of_other_lots,
            total_number_of_main_lots=body.total_number_of_main_lots,
            total_number_of_other_lots=body.total_number_of_other_lots,
            allow_create=False,
        ))
    except CoOwnershipNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return _to_response(entity, property_id)
