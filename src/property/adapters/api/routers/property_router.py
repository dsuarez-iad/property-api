from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, status

from ....application.use_cases.mark_property_as_on_promise import (
    MarkPropertyAsOnPromise,
    MarkPropertyAsOnPromiseRequest,
)
from ....application.use_cases.mark_property_as_sold import (
    MarkPropertyAsSold,
    MarkPropertyAsSoldRequest,
)
from ....application.use_cases.place_property_on_mandate import (
    PlacePropertyOnMandate,
    PlacePropertyOnMandateRequest,
)
from ....application.use_cases.revert_property_to_on_mandate import (
    RevertPropertyToOnMandate,
    RevertPropertyToOnMandateRequest,
)
from ....application.use_cases.revert_property_to_on_promise import (
    RevertPropertyToOnPromise,
    RevertPropertyToOnPromiseRequest,
)
from ....domain.exceptions import (
    InvalidStatusTransitionError,
    PropertyNotFoundError,
    TransactionNotFoundError,
)
from ....frameworks.fastapi.dependencies import (
    get_mark_as_on_promise_use_case,
    get_mark_as_sold_use_case,
    get_place_on_mandate_use_case,
    get_revert_to_on_mandate_use_case,
    get_revert_to_on_promise_use_case,
)
from ..schemas.property_schemas import (
    MarkAsOnPromiseInput,
    OnPromiseResponse,
    PlaceOnMandateInput,
    PlaceOnMandateResponse,
    PropertyStatusResponse,
    SoldResponse,
)

router = APIRouter(prefix="/properties", tags=["properties"])


@router.post("/{property_id}/mandate", response_model=PlaceOnMandateResponse)
def place_on_mandate(
    property_id: str,
    body: PlaceOnMandateInput,
    use_case: PlacePropertyOnMandate = Depends(get_place_on_mandate_use_case),
) -> PlaceOnMandateResponse:
    try:
        result = use_case.execute(
            PlacePropertyOnMandateRequest(
                property_id=property_id,
                mandate_number=body.mandate_number,
                official_price=Decimal(str(body.official_price)),
            )
        )
        return PlaceOnMandateResponse(
            property_id=result.property_id,
            status=result.status,
            mandate_number=result.mandate_number,
            official_price=float(result.official_price),
        )
    except PropertyNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidStatusTransitionError as e:
        raise HTTPException(status_code=422, detail=str(e))


@router.post("/{property_id}/promise", response_model=OnPromiseResponse)
def mark_as_on_promise(
    property_id: str,
    body: MarkAsOnPromiseInput,
    use_case: MarkPropertyAsOnPromise = Depends(get_mark_as_on_promise_use_case),
) -> OnPromiseResponse:
    try:
        result = use_case.execute(
            MarkPropertyAsOnPromiseRequest(
                property_id=property_id,
                sale_price=Decimal(str(body.sale_price)),
            )
        )
        return OnPromiseResponse(
            property_id=result.property_id,
            status=result.status,
            transaction_id=result.transaction_id,
            sale_price=float(result.sale_price),
        )
    except PropertyNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidStatusTransitionError as e:
        raise HTTPException(status_code=422, detail=str(e))


@router.post("/{property_id}/sold", response_model=SoldResponse)
def mark_as_sold(
    property_id: str,
    use_case: MarkPropertyAsSold = Depends(get_mark_as_sold_use_case),
) -> SoldResponse:
    try:
        result = use_case.execute(MarkPropertyAsSoldRequest(property_id=property_id))
        return SoldResponse(
            property_id=result.property_id,
            status=result.status,
            transaction_id=result.transaction_id,
        )
    except PropertyNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except (InvalidStatusTransitionError, TransactionNotFoundError) as e:
        raise HTTPException(status_code=422, detail=str(e))


@router.post("/{property_id}/revert-to-promise", response_model=PropertyStatusResponse)
def revert_to_on_promise(
    property_id: str,
    use_case: RevertPropertyToOnPromise = Depends(get_revert_to_on_promise_use_case),
) -> PropertyStatusResponse:
    try:
        result = use_case.execute(RevertPropertyToOnPromiseRequest(property_id=property_id))
        return PropertyStatusResponse(property_id=result.property_id, status=result.status)
    except PropertyNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except (InvalidStatusTransitionError, TransactionNotFoundError) as e:
        raise HTTPException(status_code=422, detail=str(e))


@router.post("/{property_id}/revert-to-mandate", response_model=PropertyStatusResponse)
def revert_to_on_mandate(
    property_id: str,
    use_case: RevertPropertyToOnMandate = Depends(get_revert_to_on_mandate_use_case),
) -> PropertyStatusResponse:
    try:
        result = use_case.execute(RevertPropertyToOnMandateRequest(property_id=property_id))
        return PropertyStatusResponse(property_id=result.property_id, status=result.status)
    except PropertyNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except (InvalidStatusTransitionError, TransactionNotFoundError) as e:
        raise HTTPException(status_code=422, detail=str(e))
