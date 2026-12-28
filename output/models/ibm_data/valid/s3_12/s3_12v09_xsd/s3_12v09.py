from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import ForwardRef

__NAMESPACE__ = "tns"


class AddressTypeType(StrEnum):
    BILLING = "billing"
    SHIPPING = "shipping"


class CountryType(StrEnum):
    US = "us"
    CAN = "can"


@dataclass(kw_only=True)
class AddressType:
    class Meta:
        name = "addressType"

    type_value: AddressTypeType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    country: CountryType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(kw_only=True)
class CanaddressType(AddressType):
    class Meta:
        name = "canaddressType"

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "province",
                    "type": ForwardRef("CanaddressType.Province"),
                    "namespace": "",
                },
                {
                    "name": "currency",
                    "type": ForwardRef("CanaddressType.Currency"),
                    "namespace": "",
                },
                {
                    "name": "postal",
                    "type": ForwardRef("CanaddressType.Postal"),
                    "namespace": "",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Province:
        value: str = field()

    @dataclass(kw_only=True)
    class Currency:
        value: str = field()

    @dataclass(kw_only=True)
    class Postal:
        value: str = field(
            metadata={
                "pattern": r"^(?:([A-Z]\d){3})$",
            }
        )


@dataclass(kw_only=True)
class UsaddressType(AddressType):
    class Meta:
        name = "usaddressType"

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "state",
                    "type": ForwardRef("UsaddressType.State"),
                    "namespace": "",
                },
                {
                    "name": "currency",
                    "type": ForwardRef("UsaddressType.Currency"),
                    "namespace": "",
                },
                {
                    "name": "zip",
                    "type": int,
                    "namespace": "",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class State:
        value: str = field()

    @dataclass(kw_only=True)
    class Currency:
        value: str = field()


@dataclass(kw_only=True)
class ItemType:
    class Meta:
        name = "itemType"

    address: list[AddressType | UsaddressType | CanaddressType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class Invoice:
    class Meta:
        name = "invoice"
        namespace = "tns"

    item: list[ItemType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
        },
    )
