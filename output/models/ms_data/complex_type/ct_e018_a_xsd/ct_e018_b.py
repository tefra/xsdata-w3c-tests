from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "a"


@dataclass(kw_only=True)
class FooType:
    class Meta:
        name = "fooType"

    value: str = field()
    attr_test1: int | None = field(
        default=None,
        metadata={
            "name": "attrTest1",
            "type": "Attribute",
        },
    )
    attr_test2: str | None = field(
        default=None,
        metadata={
            "name": "attrTest2",
            "type": "Attribute",
            "id": True,
        },
    )
