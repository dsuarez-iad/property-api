from fastapi import APIRouter, Depends, HTTPException

from ....application.use_cases.get_annexe_area import GetAnnexeArea, GetAnnexeAreaRequest
from ....application.use_cases.list_annexe_areas import ListAnnexeAreas, ListAnnexeAreasRequest
from ....application.use_cases.update_annexe_area import UpdateAnnexeArea, UpdateAnnexeAreaRequest
from ....domain.exceptions import AnnexeAreaNotFoundError
from ....frameworks.fastapi import dependencies
from ..schemas.annexe_area_schemas import AnnexeAreaPatchRequest, AnnexeAreaRequest, AnnexeAreaResponse

router = APIRouter(tags=["annexe-areas"])


def _to_response(entity) -> AnnexeAreaResponse:
    return AnnexeAreaResponse(
        annexe_area_id=str(entity.annexe_area_id),
        property_id=str(entity.property_id),
        annexe_area_type=entity.annexe_area_type,
        denomination=entity.denomination,
        surface_area=entity.surface_area,
        overall_condition=entity.overall_condition,
        description=entity.description,
        exposures=entity.exposures,
        equipments=entity.equipments,
    )


@router.get("/properties/{property_id}/annexe-areas", response_model=list[AnnexeAreaResponse])
def list_annexe_areas(
    property_id: str,
    use_case: ListAnnexeAreas = Depends(dependencies.get_list_annexe_areas_use_case),
):
    areas = use_case.execute(ListAnnexeAreasRequest(property_id=property_id))
    return [_to_response(a) for a in areas]


@router.get("/properties/{property_id}/annexe-areas/{annexe_area_id}", response_model=AnnexeAreaResponse)
def get_annexe_area(
    property_id: str,
    annexe_area_id: str,
    use_case: GetAnnexeArea = Depends(dependencies.get_get_annexe_area_use_case),
):
    try:
        area = use_case.execute(GetAnnexeAreaRequest(annexe_area_id=annexe_area_id))
    except AnnexeAreaNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return _to_response(area)


@router.put("/properties/{property_id}/annexe-areas/{annexe_area_id}", response_model=AnnexeAreaResponse)
def put_annexe_area(
    property_id: str,
    annexe_area_id: str,
    body: AnnexeAreaRequest,
    use_case: UpdateAnnexeArea = Depends(dependencies.get_update_annexe_area_use_case),
):
    area = use_case.execute(UpdateAnnexeAreaRequest(
        property_id=property_id,
        annexe_area_id=annexe_area_id,
        annexe_area_type=body.annexe_area_type.value,
        denomination=body.denomination,
        surface_area=body.surface_area,
        overall_condition=body.overall_condition.value if body.overall_condition else None,
        description=body.description,
        exposures=[v.value for v in body.exposures] if body.exposures else None,
        equipments=[v.value for v in body.equipments] if body.equipments else None,
        allow_create=True,
    ))
    return _to_response(area)


@router.patch("/properties/{property_id}/annexe-areas/{annexe_area_id}", response_model=AnnexeAreaResponse)
def patch_annexe_area(
    property_id: str,
    annexe_area_id: str,
    body: AnnexeAreaPatchRequest,
    use_case: UpdateAnnexeArea = Depends(dependencies.get_update_annexe_area_use_case),
):
    try:
        area = use_case.execute(UpdateAnnexeAreaRequest(
            property_id=property_id,
            annexe_area_id=annexe_area_id,
            annexe_area_type=None,
            denomination=body.denomination,
            surface_area=body.surface_area,
            overall_condition=body.overall_condition.value if body.overall_condition else None,
            description=body.description,
            exposures=[v.value for v in body.exposures] if body.exposures else None,
            equipments=[v.value for v in body.equipments] if body.equipments else None,
            allow_create=False,
        ))
    except AnnexeAreaNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return _to_response(area)
