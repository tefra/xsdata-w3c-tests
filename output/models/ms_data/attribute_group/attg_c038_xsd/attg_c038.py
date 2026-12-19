from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Test:
    class Meta:
        name = "test"

    att: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    att1: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    att2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    foo1: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    foo2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ext_foo: int | None = field(
        default=None,
        metadata={
            "name": "extFoo",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Doc(Test):
    class Meta:
        name = "doc"
