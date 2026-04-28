from fastapi import APIRouter, Depends, HTTPException

from ....application.use_cases.get_viability import GetViability, GetViabilityRequest
from ....application.use_cases.update_viability import UpdateViability, UpdateViabilityRequest
from ....domain.exceptions import ViabilityNotFoundError
from ....frameworks.fastapi import dependencies
from ..schemas.viability_schemas import ViabilityRequest, ViabilityResponse

router = APIRouter(tags=["viability"])


def _to_response(entity, property_id: str) -> ViabilityResponse:
    if entity is None:
        return ViabilityResponse(property_id=property_id)
    return ViabilityResponse(
        property_id=str(entity.property_id),
        trucks_access_required=entity.trucks_access_required,
        to_be_removed=entity.to_be_removed,
        to_be_expected=entity.to_be_expected,
        existing_networks=entity.existing_networks,
        connected_plot=entity.connected_plot,
    )


@router.get("/properties/{property_id}/viability", response_model=ViabilityResponse)
def get_viability(
    property_id: str,
    use_case: GetViability = Depends(dependencies.get_get_viability_use_case),
):
    entity = use_case.execute(GetViabilityRequest(property_id=property_id))
    return _to_response(entity, property_id)


@router.put("/properties/{property_id}/viability", response_model=ViabilityResponse)
def put_viability(
    property_id: str,
    body: ViabilityRequest,
    use_case: UpdateViability = Depends(dependencies.get_update_viability_use_case),
):
    entity = use_case.execute(UpdateViabilityRequest(
        property_id=property_id,
        trucks_access_required=body.trucks_access_required,
        to_be_removed=[v.value for v in body.to_be_removed] if body.to_be_removed is not None else None,
        to_be_expected=[v.value for v in body.to_be_expected] if body.to_be_expected is not None else None,
        existing_networks=[v.value for v in body.existing_networks] if body.existing_networks is not None else None,
        connected_plot=[v.value for v in body.connected_plot] if body.connected_plot is not None else None,
        allow_create=True,
    ))
    return _to_response(entity, property_id)


@router.patch("/properties/{property_id}/viability", response_model=ViabilityResponse)
def patch_viability(
    property_id: str,
    body: ViabilityRequest,
    use_case: UpdateViability = Depends(dependencies.get_update_viability_use_case),
):
    try:
        entity = use_case.execute(UpdateViabilityRequest(
            property_id=property_id,
            trucks_access_required=body.trucks_access_required,
            to_be_removed=[v.value for v in body.to_be_removed] if body.to_be_removed is not None else None,
            to_be_expected=[v.value for v in body.to_be_expected] if body.to_be_expected is not None else None,
            existing_networks=[v.value for v in body.existing_networks] if body.existing_networks is not None else None,
            connected_plot=[v.value for v in body.connected_plot] if body.connected_plot is not None else None,
            allow_create=False,
        ))
    except ViabilityNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return _to_response(entity, property_id)
