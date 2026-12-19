from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"

    e1: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    e2: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    e3: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    e4: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    e5: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    e6: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )


@dataclass(kw_only=True)
class Doc(Foo):
    class Meta:
        name = "doc"
