from enum import Enum


class RealEstateSegment(str, Enum):
    RESIDENTIAL = "residential"
    COMMERCIAL = "commercial"
    LAND = "land"
    PRESTIGE = "prestige"
