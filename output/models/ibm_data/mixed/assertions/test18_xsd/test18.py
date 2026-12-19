from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class X:
    a: X.A | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    b: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    c: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    d: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )

    @dataclass(kw_only=True)
    class A:
        a1: list[str] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "",
                "min_occurs": 1,
            },
        )
        a_count: int | None = field(
            default=None,
            metadata={
                "name": "aCount",
                "type": "Attribute",
            },
        )


@dataclass(kw_only=True)
class Y:
    a: Y.A | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    b: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    c: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    d: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )

    @dataclass(kw_only=True)
    class A:
        a1: list[str] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "",
                "min_occurs": 1,
            },
        )
        a_count: int | None = field(
            default=None,
            metadata={
                "name": "aCount",
                "type": "Attribute",
            },
        )


@dataclass(kw_only=True)
class Test:
    class Meta:
        name = "test"

    x: X = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    y: Y = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
