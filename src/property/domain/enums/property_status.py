from enum import Enum


class PropertyStatus(str, Enum):
    DISCOVERY = "discovery"
    ON_MANDATE = "on-mandate"
    ON_PROMISE = "on-promise"
    SOLD = "sold"
    ARCHIVED = "archived"
