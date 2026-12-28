from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"

    idrefs_attr: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "min_length": 2,
            "max_length": 3,
            "tokens": True,
            "idref": True,
        },
    )
    id1_attr: str | None = field(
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
    id2_attr: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )


@dataclass(kw_only=True)
class Test(FooType):
    class Meta:
        name = "test"
