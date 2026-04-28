from enum import Enum


class PropertyOverallCondition(str, Enum):
    NEW = "new"
    RENOVATED = "renovated"
    GOOD = "good"
    OLD = "old"
    REFORM_NEEDED = "reform-needed"
    UNDER_CONSTRUCTION = "under-construction"
    RUINED = "ruined"


class Exposure(str, Enum):
    NORTH = "north"
    SOUTH = "south"
    EAST = "east"
    WEST = "west"
