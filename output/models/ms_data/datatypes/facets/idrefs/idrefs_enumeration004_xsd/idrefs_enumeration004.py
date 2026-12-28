from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class FooIdrefsAttr(StrEnum):
    FOO = "foo"
    FOO123 = "foo123"
    FU1 = "fu1"


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"

    idrefs_attr: FooIdrefsAttr | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id_attr: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )


@dataclass(kw_only=True)
class FooType:
    class Meta:
        name = "fooType"

    foo: Foo = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Test(FooType):
    class Meta:
        name = "test"
