from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"

    foo: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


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
    att3: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    att4: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://importedXSD",
        },
    )
    att5: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Doc(Test):
    class Meta:
        name = "doc"
