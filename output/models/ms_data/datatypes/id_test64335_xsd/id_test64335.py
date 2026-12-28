from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDate

__NAMESPACE__ = "urn:products"


@dataclass(kw_only=True)
class Product:
    price: Decimal = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    description: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )


@dataclass(kw_only=True)
class Apparel(Product):
    size: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    style: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class MediaItem(Product):
    title: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    category: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class Book(MediaItem):
    author: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    publish_date: XmlDate = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class Cd(MediaItem):
    class Meta:
        name = "CD"

    artist: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    release_date: XmlDate = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class Dvd(MediaItem):
    class Meta:
        name = "DVD"

    director: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    release_date: XmlDate = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class ProductList:
    choice: list[Book | Dvd | Apparel | Cd] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "book",
                    "type": Book,
                    "namespace": "",
                },
                {
                    "name": "dvd",
                    "type": Dvd,
                    "namespace": "",
                },
                {
                    "name": "clothing",
                    "type": Apparel,
                    "namespace": "",
                },
                {
                    "name": "cd",
                    "type": Cd,
                    "namespace": "",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class Products(ProductList):
    class Meta:
        name = "products"
        namespace = "urn:products"
