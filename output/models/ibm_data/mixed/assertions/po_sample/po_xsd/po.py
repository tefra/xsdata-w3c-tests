from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from typing import ForwardRef

from output.models.ibm_data.mixed.assertions.po_sample.po_xsd.product import (
    Item,
    LongItemDefn,
    ShortItemDefn,
)


@dataclass(kw_only=True)
class Address:
    class Meta:
        name = "ADDRESS"

    street1: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    street2: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    city: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_length": 3,
            "max_length": 30,
        },
    )
    zipcode: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_length": 3,
            "max_length": 30,
        },
    )
    state: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_length": 3,
            "max_length": 30,
        },
    )
    country: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_length": 3,
            "max_length": 30,
        },
    )


@dataclass(kw_only=True)
class Buyer:
    class Meta:
        name = "BUYER"

    choice: list[
        Buyer.FName | Buyer.MiddlName | Buyer.LName | Buyer.Establishment
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "fName",
                    "type": ForwardRef("Buyer.FName"),
                    "namespace": "",
                },
                {
                    "name": "middlName",
                    "type": ForwardRef("Buyer.MiddlName"),
                    "namespace": "",
                },
                {
                    "name": "lName",
                    "type": ForwardRef("Buyer.LName"),
                    "namespace": "",
                },
                {
                    "name": "Establishment",
                    "type": ForwardRef("Buyer.Establishment"),
                    "namespace": "",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 3,
        },
    )

    @dataclass(kw_only=True)
    class FName:
        value: str = field()

    @dataclass(kw_only=True)
    class MiddlName:
        value: str = field()

    @dataclass(kw_only=True)
    class LName:
        value: str = field()

    @dataclass(kw_only=True)
    class Establishment:
        value: str = field()


@dataclass(kw_only=True)
class PoBusinessRules:
    class Meta:
        name = "PO_BUSINESS_RULES"


@dataclass(kw_only=True)
class Order1(PoBusinessRules):
    class Meta:
        name = "ORDER"

    buyer: Buyer = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    billing_address: Address = field(
        metadata={
            "name": "billing-address",
            "type": "Element",
            "namespace": "",
        }
    )
    shipping_address: Address = field(
        metadata={
            "name": "shipping-address",
            "type": "Element",
            "namespace": "",
        }
    )
    email: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
            "pattern": r"^(?:.*@.*\..*)$",
        }
    )
    items: list[Item | ShortItemDefn | LongItemDefn] = field(
        default_factory=list,
        metadata={
            "wrapper": "items",
            "name": "item",
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
        },
    )
    tax: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "",
            "min_inclusive": Decimal(0),
        }
    )
    bill_amount: Decimal = field(
        metadata={
            "name": "bill-amount",
            "type": "Element",
            "namespace": "",
            "min_inclusive": Decimal(0),
        }
    )
    currency: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class Order(Order1):
    class Meta:
        name = "order"
