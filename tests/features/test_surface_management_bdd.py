import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from property.adapters.repositories.in_memory_surface_repository import InMemorySurfaceRepository
from property.application.use_cases.get_surface import GetSurface, GetSurfaceRequest
from property.application.use_cases.update_surface import UpdateSurface, UpdateSurfaceRequest
from property.domain.entities.property_surface import PropertySurface
from property.domain.value_objects.property_id import PropertyId

scenarios("surface_management.feature")


@pytest.fixture
def surface_repo():
    return InMemorySurfaceRepository()


@pytest.fixture
def ctx():
    return {"raised_error": None}


@given("a property without a surface")
def property_without_surface(ctx):
    ctx["property_id"] = str(PropertyId.generate())


@given(parsers.parse('a property with an existing surface with living area "{area}"'))
def property_with_surface(surface_repo, ctx, area):
    pid = PropertyId.generate()
    ctx["property_id"] = str(pid)
    surface = PropertySurface.create(property_id=pid, living_area=float(area))
    surface_repo.save(surface)


@when("the agent retrieves the property surface")
def retrieve_surface(surface_repo, ctx):
    use_case = GetSurface(surface_repo)
    ctx["result"] = use_case.execute(GetSurfaceRequest(property_id=ctx["property_id"]))


@when(parsers.parse('the agent sets the surface with living area "{area}"'))
def set_surface_living_area(surface_repo, ctx, area):
    use_case = UpdateSurface(surface_repo)
    try:
        ctx["result"] = use_case.execute(UpdateSurfaceRequest(
            property_id=ctx["property_id"],
            living_area=float(area),
            allow_create=True,
        ))
    except Exception as e:
        ctx["raised_error"] = e


@when(parsers.parse('the agent sets the surface with plot area "{area}"'))
def set_surface_plot_area(surface_repo, ctx, area):
    use_case = UpdateSurface(surface_repo)
    ctx["result"] = use_case.execute(UpdateSurfaceRequest(
        property_id=ctx["property_id"],
        plot_area=float(area),
        allow_create=True,
    ))


@when(parsers.parse('the agent patches the surface living area to "{area}"'))
def patch_surface_living_area(surface_repo, ctx, area):
    use_case = UpdateSurface(surface_repo)
    ctx["result"] = use_case.execute(UpdateSurfaceRequest(
        property_id=ctx["property_id"],
        living_area=float(area),
        allow_create=False,
    ))


@when(parsers.parse('the agent tries to set a surface with living area "{area}"'))
def try_set_invalid_surface(surface_repo, ctx, area):
    use_case = UpdateSurface(surface_repo)
    try:
        use_case.execute(UpdateSurfaceRequest(
            property_id=ctx["property_id"],
            living_area=float(area),
        ))
    except Exception as e:
        ctx["raised_error"] = e


@then("an empty surface is returned for the property")
def check_empty_surface(ctx):
    assert ctx["result"] is None


@then(parsers.parse('the surface is saved with living area "{area}"'))
def check_surface_saved(surface_repo, ctx, area):
    saved = surface_repo.get_by_property_id(PropertyId(ctx["property_id"]))
    assert saved is not None
    assert saved.living_area == float(area)


@then(parsers.parse('the surface plot area is "{area}"'))
def check_plot_area(surface_repo, ctx, area):
    saved = surface_repo.get_by_property_id(PropertyId(ctx["property_id"]))
    assert saved.plot_area == float(area)


@then("the surface living area is empty")
def check_living_area_empty(surface_repo, ctx):
    saved = surface_repo.get_by_property_id(PropertyId(ctx["property_id"]))
    assert saved.living_area is None


@then(parsers.parse('the surface living area is "{area}"'))
def check_living_area(surface_repo, ctx, area):
    saved = surface_repo.get_by_property_id(PropertyId(ctx["property_id"]))
    assert saved.living_area == float(area)


@then(parsers.parse('an "{error_class}" is raised'))
def check_error_raised(ctx, error_class):
    assert ctx["raised_error"] is not None
    assert type(ctx["raised_error"]).__name__ == error_class
