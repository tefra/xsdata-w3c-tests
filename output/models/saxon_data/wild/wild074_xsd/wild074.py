from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef


@dataclass(kw_only=True)
class A2:
    class Meta:
        name = "a"

    value: str = field()


@dataclass(kw_only=True)
class A1(A2):
    class Meta:
        name = "A"


@dataclass(kw_only=True)
class Zing:
    class Meta:
        name = "zing"

    choice: list[A1 | A2 | Zing.B | Zing.C | object] = field(
        default_factory=list,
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
                {
                    "name": "b",
                    "type": ForwardRef("Zing.B"),
                    "namespace": "",
                },
                {
                    "name": "c",
                    "type": ForwardRef("Zing.C"),
                    "namespace": "",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##any",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class B:
        value: str = field()

    @dataclass(kw_only=True)
    class C:
        value: str = field()


@dataclass(kw_only=True)
class Root(Zing):
    class Meta:
        name = "root"
