from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Test:
    class Meta:
        name = "test"

    foo: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bar: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class T(Test):
    pass
