from enum import Enum


class MainSurfaceType(str, Enum):
    LIVING_AREA = "livingArea"
    CONSTRUCTIBLE_AREA = "constructibleArea"
    PLOT_AREA = "plotArea"
    GROSS_AREA = "grossArea"
