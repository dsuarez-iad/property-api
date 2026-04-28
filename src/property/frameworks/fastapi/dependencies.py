from ...adapters.repositories.in_memory_amenities_repository import InMemoryAmenitiesRepository
from ...adapters.repositories.in_memory_annexe_area_repository import InMemoryAnnexeAreaRepository
from ...adapters.repositories.in_memory_co_ownership_repository import InMemoryCoOwnershipRepository
from ...adapters.repositories.in_memory_location_repository import InMemoryLocationRepository
from ...adapters.repositories.in_memory_overall_information_repository import InMemoryOverallInformationRepository
from ...adapters.repositories.in_memory_property_repository import InMemoryPropertyRepository
from ...adapters.repositories.in_memory_room_repository import InMemoryRoomRepository
from ...adapters.repositories.in_memory_surface_repository import InMemorySurfaceRepository
from ...adapters.repositories.in_memory_transaction_repository import InMemoryTransactionRepository
from ...adapters.repositories.in_memory_unified_notes_repository import InMemoryUnifiedNotesRepository
from ...adapters.repositories.in_memory_viability_repository import InMemoryViabilityRepository
from ...application.use_cases.add_room import AddRoom
from ...application.use_cases.delete_room import DeleteRoom
from ...application.use_cases.get_amenities import GetAmenities
from ...application.use_cases.get_annexe_area import GetAnnexeArea
from ...application.use_cases.get_co_ownership import GetCoOwnership
from ...application.use_cases.get_location import GetLocation
from ...application.use_cases.get_overall_information import GetOverallInformation
from ...application.use_cases.get_room import GetRoom
from ...application.use_cases.get_surface import GetSurface
from ...application.use_cases.get_unified_notes import GetUnifiedNotes
from ...application.use_cases.get_viability import GetViability
from ...application.use_cases.list_annexe_areas import ListAnnexeAreas
from ...application.use_cases.list_rooms import ListRooms
from ...application.use_cases.mark_property_as_on_promise import MarkPropertyAsOnPromise
from ...application.use_cases.mark_property_as_sold import MarkPropertyAsSold
from ...application.use_cases.place_property_on_mandate import PlacePropertyOnMandate
from ...application.use_cases.revert_property_to_on_mandate import RevertPropertyToOnMandate
from ...application.use_cases.revert_property_to_on_promise import RevertPropertyToOnPromise
from ...application.use_cases.update_amenities import UpdateAmenities
from ...application.use_cases.update_annexe_area import UpdateAnnexeArea
from ...application.use_cases.update_co_ownership import UpdateCoOwnership
from ...application.use_cases.update_location import UpdateLocation
from ...application.use_cases.update_overall_information import UpdateOverallInformation
from ...application.use_cases.update_room import UpdateRoom
from ...application.use_cases.update_surface import UpdateSurface
from ...application.use_cases.update_unified_notes import UpdateUnifiedNotes
from ...application.use_cases.update_viability import UpdateViability

# Module-level singletons — replace with session-scoped SQLAlchemy adapters in production
_property_repo = InMemoryPropertyRepository()
_transaction_repo = InMemoryTransactionRepository()
_location_repo = InMemoryLocationRepository()
_surface_repo = InMemorySurfaceRepository()
_amenities_repo = InMemoryAmenitiesRepository()
_viability_repo = InMemoryViabilityRepository()
_co_ownership_repo = InMemoryCoOwnershipRepository()
_overall_information_repo = InMemoryOverallInformationRepository()
_unified_notes_repo = InMemoryUnifiedNotesRepository()
_room_repo = InMemoryRoomRepository()
_annexe_area_repo = InMemoryAnnexeAreaRepository()


def get_place_on_mandate_use_case() -> PlacePropertyOnMandate:
    return PlacePropertyOnMandate(_property_repo)


def get_mark_as_on_promise_use_case() -> MarkPropertyAsOnPromise:
    return MarkPropertyAsOnPromise(_property_repo, _transaction_repo)


def get_mark_as_sold_use_case() -> MarkPropertyAsSold:
    return MarkPropertyAsSold(_property_repo, _transaction_repo)


def get_revert_to_on_promise_use_case() -> RevertPropertyToOnPromise:
    return RevertPropertyToOnPromise(_property_repo, _transaction_repo)


def get_revert_to_on_mandate_use_case() -> RevertPropertyToOnMandate:
    return RevertPropertyToOnMandate(_property_repo, _transaction_repo)


def get_get_location_use_case() -> GetLocation:
    return GetLocation(_location_repo)


def get_update_location_use_case() -> UpdateLocation:
    return UpdateLocation(_location_repo)


def get_get_surface_use_case() -> GetSurface:
    return GetSurface(_surface_repo)


def get_update_surface_use_case() -> UpdateSurface:
    return UpdateSurface(_surface_repo)


def get_get_amenities_use_case() -> GetAmenities:
    return GetAmenities(_amenities_repo)


def get_update_amenities_use_case() -> UpdateAmenities:
    return UpdateAmenities(_amenities_repo)


def get_get_viability_use_case() -> GetViability:
    return GetViability(_viability_repo)


def get_update_viability_use_case() -> UpdateViability:
    return UpdateViability(_viability_repo)


def get_get_co_ownership_use_case() -> GetCoOwnership:
    return GetCoOwnership(_co_ownership_repo)


def get_update_co_ownership_use_case() -> UpdateCoOwnership:
    return UpdateCoOwnership(_co_ownership_repo)


def get_get_overall_information_use_case() -> GetOverallInformation:
    return GetOverallInformation(_overall_information_repo)


def get_update_overall_information_use_case() -> UpdateOverallInformation:
    return UpdateOverallInformation(_overall_information_repo)


def get_get_unified_notes_use_case() -> GetUnifiedNotes:
    return GetUnifiedNotes(_unified_notes_repo)


def get_update_unified_notes_use_case() -> UpdateUnifiedNotes:
    return UpdateUnifiedNotes(_unified_notes_repo)


def get_list_rooms_use_case() -> ListRooms:
    return ListRooms(_room_repo)


def get_get_room_use_case() -> GetRoom:
    return GetRoom(_room_repo)


def get_add_room_use_case() -> AddRoom:
    return AddRoom(_room_repo)


def get_update_room_use_case() -> UpdateRoom:
    return UpdateRoom(_room_repo)


def get_delete_room_use_case() -> DeleteRoom:
    return DeleteRoom(_room_repo)


def get_list_annexe_areas_use_case() -> ListAnnexeAreas:
    return ListAnnexeAreas(_annexe_area_repo)


def get_get_annexe_area_use_case() -> GetAnnexeArea:
    return GetAnnexeArea(_annexe_area_repo)


def get_update_annexe_area_use_case() -> UpdateAnnexeArea:
    return UpdateAnnexeArea(_annexe_area_repo)
