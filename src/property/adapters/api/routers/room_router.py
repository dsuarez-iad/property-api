from fastapi import APIRouter, Depends, HTTPException

from ....application.use_cases.add_room import AddRoom, AddRoomRequest
from ....application.use_cases.delete_room import DeleteRoom, DeleteRoomRequest
from ....application.use_cases.get_room import GetRoom, GetRoomRequest
from ....application.use_cases.list_rooms import ListRooms, ListRoomsRequest
from ....application.use_cases.update_room import UpdateRoom, UpdateRoomRequest
from ....domain.exceptions import RoomNotFoundError
from ....frameworks.fastapi import dependencies
from ..schemas.room_schemas import RoomPatchRequest, RoomRequest, RoomResponse

router = APIRouter(tags=["rooms"])


def _to_response(entity) -> RoomResponse:
    return RoomResponse(
        room_id=str(entity.room_id),
        property_id=str(entity.property_id),
        room_type=entity.room_type,
        sub_type=entity.sub_type,
        denomination=entity.denomination,
        surface_area=entity.surface_area,
        description=entity.description,
        exposures=entity.exposures,
        storey=entity.storey,
        equipments=entity.equipments,
        overall_condition=entity.overall_condition,
        flooring=entity.flooring,
        glazing=entity.glazing,
    )


@router.get("/properties/{property_id}/rooms", response_model=list[RoomResponse])
def list_rooms(
    property_id: str,
    use_case: ListRooms = Depends(dependencies.get_list_rooms_use_case),
):
    rooms = use_case.execute(ListRoomsRequest(property_id=property_id))
    return [_to_response(r) for r in rooms]


@router.get("/properties/{property_id}/rooms/{room_id}", response_model=RoomResponse)
def get_room(
    property_id: str,
    room_id: str,
    use_case: GetRoom = Depends(dependencies.get_get_room_use_case),
):
    try:
        room = use_case.execute(GetRoomRequest(room_id=room_id))
    except RoomNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return _to_response(room)


@router.post("/properties/{property_id}/rooms", response_model=RoomResponse, status_code=201)
def add_room(
    property_id: str,
    body: RoomRequest,
    use_case: AddRoom = Depends(dependencies.get_add_room_use_case),
):
    room = use_case.execute(AddRoomRequest(
        property_id=property_id,
        room_type=body.room_type.value,
        sub_type=body.sub_type.value if body.sub_type else None,
        denomination=body.denomination,
        surface_area=body.surface_area,
        description=body.description,
        exposures=[v.value for v in body.exposures] if body.exposures else None,
        storey=body.storey,
        equipments=[v.value for v in body.equipments] if body.equipments else None,
        overall_condition=body.overall_condition.value if body.overall_condition else None,
        flooring=body.flooring.value if body.flooring else None,
        glazing=body.glazing.value if body.glazing else None,
    ))
    return _to_response(room)


@router.put("/properties/{property_id}/rooms/{room_id}", response_model=RoomResponse)
def put_room(
    property_id: str,
    room_id: str,
    body: RoomRequest,
    use_case: UpdateRoom = Depends(dependencies.get_update_room_use_case),
):
    try:
        room = use_case.execute(UpdateRoomRequest(
            room_id=room_id,
            room_type=body.room_type.value,
            sub_type=body.sub_type.value if body.sub_type else None,
            denomination=body.denomination,
            surface_area=body.surface_area,
            description=body.description,
            exposures=[v.value for v in body.exposures] if body.exposures else None,
            storey=body.storey,
            equipments=[v.value for v in body.equipments] if body.equipments else None,
            overall_condition=body.overall_condition.value if body.overall_condition else None,
            flooring=body.flooring.value if body.flooring else None,
            glazing=body.glazing.value if body.glazing else None,
            allow_replace=True,
        ))
    except RoomNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return _to_response(room)


@router.patch("/properties/{property_id}/rooms/{room_id}", response_model=RoomResponse)
def patch_room(
    property_id: str,
    room_id: str,
    body: RoomPatchRequest,
    use_case: UpdateRoom = Depends(dependencies.get_update_room_use_case),
):
    try:
        room = use_case.execute(UpdateRoomRequest(
            room_id=room_id,
            room_type=body.room_type.value if body.room_type else None,
            sub_type=body.sub_type.value if body.sub_type else None,
            denomination=body.denomination,
            surface_area=body.surface_area,
            description=body.description,
            exposures=[v.value for v in body.exposures] if body.exposures else None,
            storey=body.storey,
            equipments=[v.value for v in body.equipments] if body.equipments else None,
            overall_condition=body.overall_condition.value if body.overall_condition else None,
            flooring=body.flooring.value if body.flooring else None,
            glazing=body.glazing.value if body.glazing else None,
            allow_replace=False,
        ))
    except RoomNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return _to_response(room)


@router.delete("/properties/{property_id}/rooms/{room_id}", status_code=204)
def delete_room(
    property_id: str,
    room_id: str,
    use_case: DeleteRoom = Depends(dependencies.get_delete_room_use_case),
):
    try:
        use_case.execute(DeleteRoomRequest(room_id=room_id))
    except RoomNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
