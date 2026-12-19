from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class A1:
    class Meta:
        name = "A"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class A2:
    class Meta:
        name = "a"

    value: str = field()


@dataclass(kw_only=True)
class Zing:
    class Meta:
        name = "zing"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "process_contents": "skip",
        },
    )
    a_or_a: A1 | A2 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "A",
                    "type": A1,
                },
                {
                    "name": "a",
                    "type": A2,
                },
            ),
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


@dataclass(kw_only=True)
class Root(Zing):
    class Meta:
        name = "root"
