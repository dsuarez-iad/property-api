from dataclasses import dataclass
from decimal import Decimal

from ...domain.exceptions import PropertyNotFoundError
from ...domain.repositories.property_repository import PropertyRepository
from ...domain.value_objects.mandate import Mandate
from ...domain.value_objects.property_id import PropertyId


@dataclass
class PlacePropertyOnMandateRequest:
    property_id: str
    mandate_number: str
    official_price: Decimal


@dataclass
class PlacePropertyOnMandateResponse:
    property_id: str
    status: str
    mandate_number: str
    official_price: Decimal


class PlacePropertyOnMandate:
    def __init__(self, property_repository: PropertyRepository) -> None:
        self._property_repository = property_repository

    def execute(self, request: PlacePropertyOnMandateRequest) -> PlacePropertyOnMandateResponse:
        prop = self._property_repository.get(PropertyId(request.property_id))
        if prop is None:
            raise PropertyNotFoundError(request.property_id)

        mandate = Mandate.create(
            mandate_number=request.mandate_number,
            official_price=request.official_price,
        )
        prop.on_mandate(mandate)
        self._property_repository.update(prop)

        return PlacePropertyOnMandateResponse(
            property_id=str(prop.property_id),
            status=prop.status.value,
            mandate_number=mandate.mandate_number,
            official_price=mandate.official_price,
        )
