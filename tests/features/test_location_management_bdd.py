import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from property.adapters.repositories.in_memory_location_repository import InMemoryLocationRepository
from property.application.use_cases.get_location import GetLocation, GetLocationRequest
from property.application.use_cases.update_location import UpdateLocation, UpdateLocationRequest
from property.domain.entities.property_location import PropertyLocation
from property.domain.exceptions import LocationNotFoundError
from property.domain.value_objects.property_id import PropertyId

scenarios("location_management.feature")


@pytest.fixture
def location_repo() -> InMemoryLocationRepository:
    return InMemoryLocationRepository()


@pytest.fixture
def ctx() -> dict:
    return {"raised_error": None}


# ---------------------------------------------------------------------------
# Given steps
# ---------------------------------------------------------------------------


@given("a property without a location")
def property_without_location(ctx):
    ctx["property_id"] = str(PropertyId.generate())


@given('a property with an existing location in "Paris"')
def property_with_location_in_paris(location_repo, ctx):
    property_id = PropertyId.generate()
    ctx["property_id"] = str(property_id)
    location = PropertyLocation.create(
        property_id=property_id,
        street_name="Rue de la Paix",
        postal_code="75001",
        city="Paris",
        country="France",
        country_code="FR",
    )
    location_repo.save(location)


# ---------------------------------------------------------------------------
# When steps
# ---------------------------------------------------------------------------


@when("the agent retrieves the property location")
def retrieve_location(location_repo, ctx):
    use_case = GetLocation(location_repo)
    try:
        ctx["result"] = use_case.execute(GetLocationRequest(property_id=ctx["property_id"]))
    except LocationNotFoundError:
        ctx["result"] = None


@when(parsers.parse(
    'the agent sets the location with street "{street}", postal code "{postal_code}", '
    'city "{city}", country "{country}", country code "{country_code}"'
))
def set_location(location_repo, ctx, street, postal_code, city, country, country_code):
    use_case = UpdateLocation(location_repo)
    try:
        ctx["result"] = use_case.execute(UpdateLocationRequest(
            property_id=ctx["property_id"],
            street_name=street,
            postal_code=postal_code,
            city=city,
            country=country,
            country_code=country_code,
            allow_create=True,
        ))
    except Exception as e:
        ctx["raised_error"] = e


@when(parsers.parse('the agent patches the location city to "{city}"'))
def patch_location_city(location_repo, ctx, city):
    use_case = UpdateLocation(location_repo)
    ctx["result"] = use_case.execute(UpdateLocationRequest(
        property_id=ctx["property_id"],
        city=city,
        allow_create=False,
    ))


# ---------------------------------------------------------------------------
# Then steps
# ---------------------------------------------------------------------------


@then("a location not found error is raised")
def check_location_not_found(ctx):
    assert ctx["result"] is None


@then(parsers.parse('the location is saved with street "{street}" and city "{city}"'))
def check_location_saved(location_repo, ctx, street, city):
    saved = location_repo.get_by_property_id(PropertyId(ctx["property_id"]))
    assert saved is not None
    assert saved.street_name == street
    assert saved.city == city


@then(parsers.parse('the location city is "{city}"'))
def check_location_city(location_repo, ctx, city):
    saved = location_repo.get_by_property_id(PropertyId(ctx["property_id"]))
    assert saved.city == city


@then("the street name is preserved")
def check_street_preserved(location_repo, ctx):
    saved = location_repo.get_by_property_id(PropertyId(ctx["property_id"]))
    assert saved.street_name == "Rue de la Paix"


@then(parsers.parse('an "{error_class}" is raised'))
def check_error_raised(ctx, error_class):
    assert ctx["raised_error"] is not None, "Expected an error but none was raised"
    assert type(ctx["raised_error"]).__name__ == error_class
