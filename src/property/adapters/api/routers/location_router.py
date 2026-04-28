from fastapi import APIRouter, Depends, HTTPException, status

from ....application.use_cases.get_location import GetLocation, GetLocationRequest
from ....application.use_cases.update_location import UpdateLocation, UpdateLocationRequest
from ....domain.exceptions import (
    InvalidPostalCodeError,
    LocationNotFoundError,
    PropertyNotFoundError,
)
from ....frameworks.fastapi.dependencies import (
    get_get_location_use_case,
    get_update_location_use_case,
)
from ..schemas.location_schemas import (
    LocationResponse,
    PatchLocationInput,
    ReplaceLocationInput,
)

router = APIRouter(prefix="/properties", tags=["location"])


def _to_response(result) -> LocationResponse:
    return LocationResponse(
        property_id=result.property_id,
        street_name=result.street_name,
        postal_code=result.postal_code,
        city=result.city,
        country=result.country,
        country_code=result.country_code,
        street_number=result.street_number,
        street_complement=result.street_complement,
        latitude=result.latitude,
        longitude=result.longitude,
        state=result.state,
        locality=result.locality,
        sub_locality=result.sub_locality,
        sub_region=result.sub_region,
        formatted_address=result.formatted_address,
        origin=result.origin,
        precision=result.precision,
        administrative_areas=result.administrative_areas,
    )


@router.get("/{property_id}/location", response_model=LocationResponse)
def get_location(
    property_id: str,
    use_case: GetLocation = Depends(get_get_location_use_case),
) -> LocationResponse:
    try:
        result = use_case.execute(GetLocationRequest(property_id=property_id))
        return _to_response(result)
    except LocationNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except PropertyNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{property_id}/location", response_model=LocationResponse)
def replace_location(
    property_id: str,
    body: ReplaceLocationInput,
    use_case: UpdateLocation = Depends(get_update_location_use_case),
) -> LocationResponse:
    try:
        result = use_case.execute(UpdateLocationRequest(
            property_id=property_id,
            street_name=body.street_name,
            postal_code=body.postal_code,
            city=body.city,
            country=body.country,
            country_code=body.country_code,
            street_number=body.street_number,
            street_complement=body.street_complement,
            latitude=body.latitude,
            longitude=body.longitude,
            state=body.state,
            locality=body.locality,
            sub_locality=body.sub_locality,
            sub_region=body.sub_region,
            formatted_address=body.formatted_address,
            origin=body.origin,
            precision=body.precision,
            allow_create=True,
        ))
        return _to_response(result)
    except InvalidPostalCodeError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except PropertyNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.patch("/{property_id}/location", response_model=LocationResponse)
def patch_location(
    property_id: str,
    body: PatchLocationInput,
    use_case: UpdateLocation = Depends(get_update_location_use_case),
) -> LocationResponse:
    try:
        result = use_case.execute(UpdateLocationRequest(
            property_id=property_id,
            street_name=body.street_name,
            postal_code=body.postal_code,
            city=body.city,
            country=body.country,
            country_code=body.country_code,
            street_number=body.street_number,
            street_complement=body.street_complement,
            latitude=body.latitude,
            longitude=body.longitude,
            state=body.state,
            locality=body.locality,
            sub_locality=body.sub_locality,
            sub_region=body.sub_region,
            formatted_address=body.formatted_address,
            origin=body.origin,
            precision=body.precision,
            allow_create=False,
        ))
        return _to_response(result)
    except LocationNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidPostalCodeError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except PropertyNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
