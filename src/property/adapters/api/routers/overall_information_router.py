from fastapi import APIRouter, Depends, HTTPException

from ....application.use_cases.get_overall_information import GetOverallInformation, GetOverallInformationRequest
from ....application.use_cases.update_overall_information import UpdateOverallInformation, UpdateOverallInformationRequest
from ....domain.exceptions import OverallInformationNotFoundError
from ....frameworks.fastapi import dependencies
from ..schemas.overall_information_schemas import OverallInformationRequest, OverallInformationResponse

router = APIRouter(tags=["overall-information"])


def _to_response(entity, property_id: str) -> OverallInformationResponse:
    if entity is None:
        return OverallInformationResponse(property_id=property_id)
    return OverallInformationResponse(
        property_id=str(entity.property_id),
        administrative_reference=entity.administrative_reference,
        description=entity.description,
        taxes=entity.taxes,
        charges=entity.charges,
        construction_year=entity.construction_year,
        joint_ownership_sides=entity.joint_ownership_sides,
        easement=entity.easement,
        exposures=entity.exposures,
        stories=entity.stories,
        has_single_storey=entity.has_single_storey,
        level_in_building=entity.level_in_building,
        building_levels_count=entity.building_levels_count,
        number_of_apartments=entity.number_of_apartments,
        number_of_possible_constructions=entity.number_of_possible_constructions,
        rooms_count=entity.rooms_count,
        overall_condition=entity.overall_condition,
    )


@router.get("/properties/{property_id}/overall-information", response_model=OverallInformationResponse)
def get_overall_information(
    property_id: str,
    use_case: GetOverallInformation = Depends(dependencies.get_get_overall_information_use_case),
):
    entity = use_case.execute(GetOverallInformationRequest(property_id=property_id))
    return _to_response(entity, property_id)


@router.put("/properties/{property_id}/overall-information", response_model=OverallInformationResponse)
def put_overall_information(
    property_id: str,
    body: OverallInformationRequest,
    use_case: UpdateOverallInformation = Depends(dependencies.get_update_overall_information_use_case),
):
    entity = use_case.execute(UpdateOverallInformationRequest(
        property_id=property_id,
        administrative_reference=body.administrative_reference,
        description=body.description,
        taxes=body.taxes,
        charges=body.charges,
        construction_year=body.construction_year,
        joint_ownership_sides=body.joint_ownership_sides,
        easement=body.easement,
        exposures=[v.value for v in body.exposures] if body.exposures is not None else None,
        stories=body.stories,
        has_single_storey=body.has_single_storey,
        level_in_building=body.level_in_building,
        building_levels_count=body.building_levels_count,
        number_of_apartments=body.number_of_apartments,
        number_of_possible_constructions=body.number_of_possible_constructions,
        rooms_count=body.rooms_count,
        overall_condition=body.overall_condition.value if body.overall_condition else None,
        allow_create=True,
    ))
    return _to_response(entity, property_id)


@router.patch("/properties/{property_id}/overall-information", response_model=OverallInformationResponse)
def patch_overall_information(
    property_id: str,
    body: OverallInformationRequest,
    use_case: UpdateOverallInformation = Depends(dependencies.get_update_overall_information_use_case),
):
    try:
        entity = use_case.execute(UpdateOverallInformationRequest(
            property_id=property_id,
            administrative_reference=body.administrative_reference,
            description=body.description,
            taxes=body.taxes,
            charges=body.charges,
            construction_year=body.construction_year,
            joint_ownership_sides=body.joint_ownership_sides,
            easement=body.easement,
            exposures=[v.value for v in body.exposures] if body.exposures is not None else None,
            stories=body.stories,
            has_single_storey=body.has_single_storey,
            level_in_building=body.level_in_building,
            building_levels_count=body.building_levels_count,
            number_of_apartments=body.number_of_apartments,
            number_of_possible_constructions=body.number_of_possible_constructions,
            rooms_count=body.rooms_count,
            overall_condition=body.overall_condition.value if body.overall_condition else None,
            allow_create=False,
        ))
    except OverallInformationNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return _to_response(entity, property_id)
