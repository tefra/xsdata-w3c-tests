from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.example.com/IPO"


class ItemDeliveryShipBy(StrEnum):
    AIR = "air"
    LAND = "land"
    ANY = "any"
