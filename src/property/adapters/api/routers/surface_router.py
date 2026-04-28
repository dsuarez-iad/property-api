from fastapi import APIRouter, Depends, HTTPException

from ....application.use_cases.get_surface import GetSurface, GetSurfaceRequest
from ....application.use_cases.update_surface import UpdateSurface, UpdateSurfaceRequest
from ....frameworks.fastapi import dependencies
from ..schemas.surface_schemas import SurfaceRequest, SurfaceResponse

router = APIRouter(tags=["surface"])


def _to_response(entity, property_id: str) -> SurfaceResponse:
    if entity is None:
        return SurfaceResponse(property_id=property_id)
    return SurfaceResponse(
        property_id=str(entity.property_id),
        living_area=entity.living_area,
        constructible_area=entity.constructible_area,
        plot_area=entity.plot_area,
        gross_area=entity.gross_area,
        main_surface_type=entity.main_surface_type,
        main_surface=entity.main_surface,
    )


@router.get("/properties/{property_id}/surface", response_model=SurfaceResponse)
def get_surface(
    property_id: str,
    use_case: GetSurface = Depends(dependencies.get_get_surface_use_case),
):
    entity = use_case.execute(GetSurfaceRequest(property_id=property_id))
    return _to_response(entity, property_id)


@router.put("/properties/{property_id}/surface", response_model=SurfaceResponse)
def put_surface(
    property_id: str,
    body: SurfaceRequest,
    use_case: UpdateSurface = Depends(dependencies.get_update_surface_use_case),
):
    entity = use_case.execute(UpdateSurfaceRequest(
        property_id=property_id,
        living_area=body.living_area,
        constructible_area=body.constructible_area,
        plot_area=body.plot_area,
        gross_area=body.gross_area,
        allow_create=True,
    ))
    return _to_response(entity, property_id)


@router.patch("/properties/{property_id}/surface", response_model=SurfaceResponse)
def patch_surface(
    property_id: str,
    body: SurfaceRequest,
    use_case: UpdateSurface = Depends(dependencies.get_update_surface_use_case),
):
    try:
        entity = use_case.execute(UpdateSurfaceRequest(
            property_id=property_id,
            living_area=body.living_area,
            constructible_area=body.constructible_area,
            plot_area=body.plot_area,
            gross_area=body.gross_area,
            allow_create=False,
        ))
    except Exception as e:
        from ....domain.exceptions import SurfaceNotFoundError
        if isinstance(e, SurfaceNotFoundError):
            raise HTTPException(status_code=404, detail=str(e))
        raise
    return _to_response(entity, property_id)
