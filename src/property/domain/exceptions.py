class PropertyDomainError(Exception):
    pass


class PropertyNotFoundError(PropertyDomainError):
    def __init__(self, property_id: str) -> None:
        super().__init__(f"Property {property_id} not found")
        self.property_id = property_id


class InvalidStatusTransitionError(PropertyDomainError):
    def __init__(self, from_status: str, to_status: str) -> None:
        super().__init__(f"Cannot transition property from '{from_status}' to '{to_status}'")
        self.from_status = from_status
        self.to_status = to_status


class TransactionNotFoundError(PropertyDomainError):
    def __init__(self, property_id: str) -> None:
        super().__init__(f"No active transaction found for property {property_id}")
        self.property_id = property_id


class MandateRequiredError(PropertyDomainError):
    def __init__(self) -> None:
        super().__init__("A mandate is required for this operation")


class LocationNotFoundError(PropertyDomainError):
    def __init__(self, property_id: str) -> None:
        super().__init__(f"No location found for property {property_id}")
        self.property_id = property_id


class InvalidPostalCodeError(PropertyDomainError):
    def __init__(self, postal_code: str, country_code: str) -> None:
        super().__init__(f"Postal code '{postal_code}' is invalid for country '{country_code}'")
        self.postal_code = postal_code
        self.country_code = country_code


class SurfaceNotFoundError(PropertyDomainError):
    def __init__(self, property_id: str) -> None:
        super().__init__(f"No surface found for property {property_id}")
        self.property_id = property_id


class AmenitiesNotFoundError(PropertyDomainError):
    def __init__(self, property_id: str) -> None:
        super().__init__(f"No amenities found for property {property_id}")
        self.property_id = property_id


class ViabilityNotFoundError(PropertyDomainError):
    def __init__(self, property_id: str) -> None:
        super().__init__(f"No viability found for property {property_id}")
        self.property_id = property_id


class CoOwnershipNotFoundError(PropertyDomainError):
    def __init__(self, property_id: str) -> None:
        super().__init__(f"No co-ownership found for property {property_id}")
        self.property_id = property_id


class OverallInformationNotFoundError(PropertyDomainError):
    def __init__(self, property_id: str) -> None:
        super().__init__(f"No overall information found for property {property_id}")
        self.property_id = property_id


class UnifiedNotesNotFoundError(PropertyDomainError):
    def __init__(self, property_id: str) -> None:
        super().__init__(f"No unified notes found for property {property_id}")
        self.property_id = property_id


class RoomNotFoundError(PropertyDomainError):
    def __init__(self, room_id: str) -> None:
        super().__init__(f"Room {room_id} not found")
        self.room_id = room_id


class AnnexeAreaNotFoundError(PropertyDomainError):
    def __init__(self, annexe_area_id: str) -> None:
        super().__init__(f"Annexe area {annexe_area_id} not found")
        self.annexe_area_id = annexe_area_id


class InvalidEnumValueError(PropertyDomainError):
    def __init__(self, field: str, value: str) -> None:
        super().__init__(f"Invalid value '{value}' for field '{field}'")
        self.field = field
        self.value = value
