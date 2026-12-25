from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class A:
    class Meta:
        name = "a"

    value: str = field(init=False, default="e1")


@dataclass(kw_only=True)
class B:
    class Meta:
        name = "b"

    value: str = field(init=False, default="e1")


@dataclass(kw_only=True)
class E:
    class Meta:
        name = "e"

    value: str = field(init=False, default="e1")


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    a_or_other_element_or_b: list[A | str | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "a",
                    "type": A,
                    "max_occurs": 3,
                },
                {
                    "name": "b",
                    "type": str,
                    "namespace": "",
                    "empty_value": "e2",
                    "max_occurs": 6,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
