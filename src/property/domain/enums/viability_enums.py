from enum import Enum


class ToBeRemoved(str, Enum):
    OTHER = "other"
    TREE = "tree"
    ROCK = "rock"
    BUILD = "build"


class ToBeExpected(str, Enum):
    GUTTER = "gutter"
    SEPTIK_TANK = "septik-tank"
    SUMP = "sump"
    DISCHARGE_PUMP = "discharge-pump"


class ExistingNetwork(str, Enum):
    WASTEWATER = "wastewater"
    ELECTRICITY = "electricity"
    RAINWATER = "rainwater"
    DRINKING_WATER = "drinking-water"
    GAS = "gas"


class ConnectedPlot(str, Enum):
    WASTEWATER = "wastewater"
    ELECTRICITY = "electricity"
    RAINWATER = "rainwater"
    DRINKING_WATER = "drinking-water"
    GAS = "gas"
