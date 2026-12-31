from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal as Decimal_

from xsdata.models.datatype import (
    XmlDate,
    XmlDateTime,
    XmlDuration,
    XmlPeriod,
    XmlTime,
)


@dataclass(kw_only=True)
class Anyuri:
    class Meta:
        name = "anyuri"

    value: str = field()


@dataclass(kw_only=True)
class Bool:
    class Meta:
        name = "bool"

    value: bool = field()


@dataclass(kw_only=True)
class Date:
    class Meta:
        name = "date"

    value: XmlDate = field()


@dataclass(kw_only=True)
class Datetime:
    class Meta:
        name = "datetime"

    value: XmlDateTime = field()


@dataclass(kw_only=True)
class Day:
    class Meta:
        name = "day"

    value: XmlPeriod = field()


@dataclass(kw_only=True)
class Decimal:
    class Meta:
        name = "decimal"

    value: Decimal_ = field()


@dataclass(kw_only=True)
class Double:
    class Meta:
        name = "double"

    value: float = field()


@dataclass(kw_only=True)
class Duration:
    class Meta:
        name = "duration"

    value: XmlDuration = field()


@dataclass(kw_only=True)
class Entity:
    class Meta:
        name = "entity"

    value: str = field()


@dataclass(kw_only=True)
class Float:
    class Meta:
        name = "float"

    value: float = field()


@dataclass(kw_only=True)
class Hexbinary:
    class Meta:
        name = "hexbinary"

    value: bytes = field(
        metadata={
            "format": "base16",
        }
    )


@dataclass(kw_only=True)
class Int:
    class Meta:
        name = "int"

    value: int = field()


@dataclass(kw_only=True)
class Item:
    class Meta:
        name = "item"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    any_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class Month:
    class Meta:
        name = "month"

    value: XmlPeriod = field()


@dataclass(kw_only=True)
class Monthday:
    class Meta:
        name = "monthday"

    value: XmlPeriod = field()


@dataclass(kw_only=True)
class String:
    class Meta:
        name = "string"

    value: str = field()


@dataclass(kw_only=True)
class Time:
    class Meta:
        name = "time"

    value: XmlTime = field()


@dataclass(kw_only=True)
class Year:
    class Meta:
        name = "year"

    value: XmlPeriod = field()


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    choice: list[
        Entity
        | Anyuri
        | Hexbinary
        | Month
        | Day
        | Monthday
        | Year
        | Date
        | Time
        | Datetime
        | Duration
        | Decimal
        | Double
        | Float
        | Bool
        | Int
        | String
        | Item
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "entity",
                    "type": Entity,
                },
                {
                    "name": "anyuri",
                    "type": Anyuri,
                },
                {
                    "name": "hexbinary",
                    "type": Hexbinary,
                },
                {
                    "name": "month",
                    "type": Month,
                },
                {
                    "name": "day",
                    "type": Day,
                },
                {
                    "name": "monthday",
                    "type": Monthday,
                },
                {
                    "name": "year",
                    "type": Year,
                },
                {
                    "name": "date",
                    "type": Date,
                },
                {
                    "name": "time",
                    "type": Time,
                },
                {
                    "name": "datetime",
                    "type": Datetime,
                },
                {
                    "name": "duration",
                    "type": Duration,
                },
                {
                    "name": "decimal",
                    "type": Decimal,
                },
                {
                    "name": "double",
                    "type": Double,
                },
                {
                    "name": "float",
                    "type": Float,
                },
                {
                    "name": "bool",
                    "type": Bool,
                },
                {
                    "name": "int",
                    "type": Int,
                },
                {
                    "name": "string",
                    "type": String,
                },
                {
                    "name": "item",
                    "type": Item,
                },
            ),
            "min_occurs": 1,
        },
    )
