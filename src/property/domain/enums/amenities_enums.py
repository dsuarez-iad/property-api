from enum import Enum


class SecurityFeature(str, Enum):
    ALARM_OR_VIDEO = "alarm-or-video"
    ANTI_INTRUSION_ENTRANCE = "anti-intrusion-entrance"
    ARMOURED_DOOR = "armoured-door"
    CARETAKER = "caretaker"
    CLOSED = "closed"
    DIGICODE = "digicode"
    INTERCOM = "intercom"


class HeatingSystem(str, Enum):
    DISTRICT_HEATING = "district-heating"
    INDIVIDUAL = "individual"


class HeatingDistribution(str, Enum):
    BEAMED_CEILING = "beamed-ceiling"
    CONVECTORS = "convectors"
    FIREPLACE = "fireplace"
    FLOOR_CEILING = "floor-ceiling"
    FORCED_AIR_HEATING = "forced-air-heating"
    HEAT_PUMP = "heat-pump"
    INSERT_FIREPLACE = "insert-fireplace"
    INSERT_WOOD_OR_STOVES_PELLET = "insert-wood-or-stoves-pellet"
    OTHER = "other"
    PANEAL_HEATER = "paneal-heater"
    RADIANT = "radiant"
    RADIATORS = "radiators"
    REVERSIBLE_AIR_CONDITIONING = "reversible-air-conditionning"
    REVERSIBLE_FLOOR_OR_CEILING = "reversible-floor-or-ceiling"
    SPLIT_HEAT_PUMP = "split-heat-pump"
    UNDERFLOOR_HEATING_SYSTEM = "underfloor-heating-system"
    WALL_HEATING_SYSTEM = "wall-heating-system"


class HeatingPowerSupply(str, Enum):
    AEROTHERMAL = "aerothermal"
    BIOGAS = "biogas"
    BIOMASS = "biomass"
    COAL = "coal"
    DISTRICT_HEATING = "district-heating"
    ELECTRICITY = "electricity"
    FUEL = "fuel"
    GAS_TANK = "gas-tank"
    GEOTHERMAL = "geothermal"
    LPG_TANK = "LPG-tank"
    METHANE = "methane"
    NATURAL_GAS = "natural-gas"
    OTHER = "other"
    PELLET = "pellet"
    PHOTOVOLTAIC = "photovoltaic"
    SOLAR_ENERGY = "solar-energy"
    STAND_ALONE_HEATER = "stand-alone-heater"
    WOOD = "wood"


class ComfortFeature(str, Enum):
    CABLE_TV = "cable-tv"
    CONDITIONED_AIR = "conditioned-air"
    ELEVATOR = "elevator"
    MECHANICAL_VENTILATION = "mechanical-ventilation"
    OPTICAL_FIBER = "optical-fiber"
    PRM_ACCESSIBLE = "prm-accessible"
    SEPTIC_TANK = "septic-tank"
    SEWERAGE = "sewerage"
    STORAGE = "storage"
    TELEPHONE_CABLE = "telephone-cable"
