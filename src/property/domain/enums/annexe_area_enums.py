from enum import Enum


class AnnexeAreaType(str, Enum):
    TERRACE = "terrace"
    GARDEN = "garden"
    BALCONY = "balcony"
    GARAGE = "garage"
    PARKING = "parking"
    POOL = "pool"
    BASEMENT = "basement"
    OUTBUILDING = "outbuilding"
    BOX = "box"
    LOGGIA = "loggia"
    VERANDA = "veranda"
    VEGETABLE_GARDEN = "vegetable-garden"
    WINE_CELLAR = "wine-cellar"
    YARD = "yard"
    LANDSCAPED_PARK = "landscaped-park"
    BIKE_STORAGE = "bike-storage"
    GARDEN_SHED = "garden-shed"
    PATIO = "patio"
    PORCH = "porch"
    LAND = "land"


class AnnexeAreaOverallCondition(str, Enum):
    BAD = "bad"
    GOOD = "good"
    NORMAL = "normal"
    PERFECT = "perfect"
    RENOVATED = "renovated"


class AnnexeAreaEquipment(str, Enum):
    COMMON_WALL = "common-wall"
    COUPLED_WALL = "coupled-wall"
    ROOFTOP = "rooftop"
    COVERED = "covered"
    NOT_COVERED = "not-covered"
    BASEMENT = "basement"
    BOX_PARKING = "box-parking"
    GATE = "gate"
    FACE_TO_FACE = "face-to-face"
    WALL = "wall"
    FENCED = "fenced"
