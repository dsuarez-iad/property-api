import pytest

from property.domain.entities.property_surface import PropertySurface
from property.domain.exceptions import InvalidEnumValueError
from property.domain.value_objects.property_id import PropertyId


def make_surface(**overrides) -> PropertySurface:
    defaults = dict(property_id=PropertyId.generate(), living_area=80.5)
    return PropertySurface.create(**{**defaults, **overrides})


class TestPropertySurfaceCreation:
    def test_creates_with_living_area(self):
        s = make_surface(living_area=80.5)
        assert s.living_area == 80.5

    def test_optional_areas_default_to_none(self):
        s = make_surface()
        assert s.constructible_area is None
        assert s.plot_area is None
        assert s.gross_area is None

    def test_raises_on_negative_area(self):
        with pytest.raises(InvalidEnumValueError):
            make_surface(living_area=-1.0)

    def test_main_surface_type_is_living_area_when_set(self):
        s = make_surface(living_area=80.0)
        assert s.main_surface_type == "livingArea"

    def test_main_surface_type_is_plot_when_only_plot_set(self):
        s = PropertySurface.create(property_id=PropertyId.generate(), plot_area=500.0)
        assert s.main_surface_type == "plotArea"

    def test_main_surface_type_is_none_when_no_areas(self):
        s = PropertySurface.create(property_id=PropertyId.generate())
        assert s.main_surface_type is None


class TestPropertySurfaceChange:
    def test_updates_area(self):
        s = make_surface(living_area=80.0)
        s.change(living_area=100.0)
        assert s.living_area == 100.0

    def test_raises_on_negative_area_in_change(self):
        s = make_surface(living_area=80.0)
        with pytest.raises(InvalidEnumValueError):
            s.change(living_area=-5.0)
