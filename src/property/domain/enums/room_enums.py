from enum import Enum


class RoomType(str, Enum):
    BEDROOM = "bedroom"
    LIVING_ROOM = "living-room"
    SALON = "salon"
    KITCHEN = "kitchen"
    BATHROOM = "bathroom"
    TOILET = "toilet"
    WASHROOM = "washroom"
    DINING_ROOM = "dining-room"
    MEZZANINE = "mezzanine"
    OFFICE = "office"
    STUDIO = "studio"
    LANDING = "landing"
    CELLAR = "cellar"
    DRESSING_ROOM = "dressing-room"
    ENTRANCE_HALL = "entrance-hall"
    LAUNDRY_ROOM = "laundry-room"
    GARAGE = "garage"
    ATTIC = "attic"
    STORAGE_ROOM = "storage-room"
    WORKSHOP = "workshop"


class RoomSubType(str, Enum):
    MASTER_SUITE = "master-suite"
    OPEN = "open"
    SEPARATE = "separate"
    KITCHENETTE = "kitchenette"
    SIMPLE = "simple"
    DOUBLE = "double"
    TRIPLE = "triple"


class RoomOverallCondition(str, Enum):
    BAD = "bad"
    GOOD = "good"
    NORMAL = "normal"
    PERFECT = "perfect"
    RENOVATED = "renovated"


class RoomFlooring(str, Enum):
    LINOLEUM = "linoleum"
    OTHER = "other"
    PARQUET = "parquet"
    RUG = "rug"
    TILING = "tiling"


class RoomGlazing(str, Enum):
    DOUBLE = "double"
    SIMPLE = "simple"
    TRIPLE = "triple"


class RoomEquipment(str, Enum):
    TOILET = "toilet"
    BALNEO = "balneo"
    FURNISHED = "furnished"
    TOWEL_DRYER = "towel-dryer"
    SIMPLE_VANITY_SINKS = "simple-vanity-sinks"
    TWIN_VANITY_SINKS = "twin-vanity-sinks"
    SHOWER = "shower"
    ITALIAN_SHOWER = "italian-shower"
    BATH = "bath"
    BIDET = "bidet"
    POLIBAN = "poliban"
    BATHROOM = "bathroom"
    WASHROOM = "washroom"
    DRESSING = "dressing"
    CLOSET = "closet"
    FRIDGE = "fridge"
    OVEN = "oven"
    HOTPLATE = "hotplate"
    FITTED = "fitted"
    EQUIPPED_KITCHEN = "equipped-kitchen"
    DISHWASHER = "dishwasher"
    OTHER = "other"
    HAND_WASH = "hand-wash"
