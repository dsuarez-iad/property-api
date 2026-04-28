from fastapi import APIRouter, Depends, HTTPException

from ....application.use_cases.get_amenities import GetAmenities, GetAmenitiesRequest
from ....application.use_cases.update_amenities import UpdateAmenities, UpdateAmenitiesRequest
from ....domain.exceptions import AmenitiesNotFoundError
from ....frameworks.fastapi import dependencies
from ..schemas.amenities_schemas import AmenitiesRequest, AmenitiesResponse

router = APIRouter(tags=["amenities"])


def _to_response(entity, property_id: str) -> AmenitiesResponse:
    if entity is None:
        return AmenitiesResponse(property_id=property_id)
    return AmenitiesResponse(
        property_id=str(entity.property_id),
        residence=entity.residence,
        closed_residence=entity.closed_residence,
        security=entity.security,
        heating_system=entity.heating_system,
        heating_distribution=entity.heating_distribution,
        heating_power_supply=entity.heating_power_supply,
        comfort=entity.comfort,
    )


@router.get("/properties/{property_id}/amenities", response_model=AmenitiesResponse)
def get_amenities(
    property_id: str,
    use_case: GetAmenities = Depends(dependencies.get_get_amenities_use_case),
):
    entity = use_case.execute(GetAmenitiesRequest(property_id=property_id))
    return _to_response(entity, property_id)


@router.put("/properties/{property_id}/amenities", response_model=AmenitiesResponse)
def put_amenities(
    property_id: str,
    body: AmenitiesRequest,
    use_case: UpdateAmenities = Depends(dependencies.get_update_amenities_use_case),
):
    entity = use_case.execute(UpdateAmenitiesRequest(
        property_id=property_id,
        residence=body.residence,
        closed_residence=body.closed_residence,
        security=[v.value for v in body.security] if body.security is not None else None,
        heating_system=[v.value for v in body.heating_system] if body.heating_system is not None else None,
        heating_distribution=[v.value for v in body.heating_distribution] if body.heating_distribution is not None else None,
        heating_power_supply=[v.value for v in body.heating_power_supply] if body.heating_power_supply is not None else None,
        comfort=[v.value for v in body.comfort] if body.comfort is not None else None,
        allow_create=True,
    ))
    return _to_response(entity, property_id)


@router.patch("/properties/{property_id}/amenities", response_model=AmenitiesResponse)
def patch_amenities(
    property_id: str,
    body: AmenitiesRequest,
    use_case: UpdateAmenities = Depends(dependencies.get_update_amenities_use_case),
):
    try:
        entity = use_case.execute(UpdateAmenitiesRequest(
            property_id=property_id,
            residence=body.residence,
            closed_residence=body.closed_residence,
            security=[v.value for v in body.security] if body.security is not None else None,
            heating_system=[v.value for v in body.heating_system] if body.heating_system is not None else None,
            heating_distribution=[v.value for v in body.heating_distribution] if body.heating_distribution is not None else None,
            heating_power_supply=[v.value for v in body.heating_power_supply] if body.heating_power_supply is not None else None,
            comfort=[v.value for v in body.comfort] if body.comfort is not None else None,
            allow_create=False,
        ))
    except AmenitiesNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return _to_response(entity, property_id)
