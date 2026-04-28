import pytest

from property.adapters.repositories.in_memory_surface_repository import InMemorySurfaceRepository
from property.application.use_cases.update_surface import UpdateSurface, UpdateSurfaceRequest
from property.domain.exceptions import SurfaceNotFoundError
from property.domain.value_objects.property_id import PropertyId


@pytest.fixture
def repo():
    return InMemorySurfaceRepository()


@pytest.fixture
def use_case(repo):
    return UpdateSurface(repo)


class TestCreateSurface:
    def test_creates_when_does_not_exist(self, use_case, repo):
        pid = str(PropertyId.generate())
        use_case.execute(UpdateSurfaceRequest(property_id=pid, living_area=80.0))
        assert repo.get_by_property_id(PropertyId(pid)) is not None

    def test_returns_saved_surface(self, use_case):
        pid = str(PropertyId.generate())
        result = use_case.execute(UpdateSurfaceRequest(property_id=pid, living_area=80.0))
        assert result.living_area == 80.0


class TestReplaceSurface:
    def test_replaces_existing(self, use_case, repo):
        pid = str(PropertyId.generate())
        use_case.execute(UpdateSurfaceRequest(property_id=pid, living_area=80.0))
        use_case.execute(UpdateSurfaceRequest(property_id=pid, living_area=None, plot_area=200.0))
        saved = repo.get_by_property_id(PropertyId(pid))
        assert saved.living_area is None
        assert saved.plot_area == 200.0


class TestPatchSurface:
    def test_raises_when_not_found(self, use_case):
        with pytest.raises(SurfaceNotFoundError):
            use_case.execute(UpdateSurfaceRequest(
                property_id=str(PropertyId.generate()),
                living_area=80.0,
                allow_create=False,
            ))

    def test_preserves_existing_fields(self, use_case, repo):
        pid = str(PropertyId.generate())
        use_case.execute(UpdateSurfaceRequest(property_id=pid, living_area=80.0, plot_area=200.0))
        use_case.execute(UpdateSurfaceRequest(property_id=pid, living_area=90.0, allow_create=False))
        saved = repo.get_by_property_id(PropertyId(pid))
        assert saved.living_area == 90.0
        assert saved.plot_area == 200.0
