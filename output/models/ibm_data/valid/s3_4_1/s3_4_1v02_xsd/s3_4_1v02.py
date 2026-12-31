from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "a"


@dataclass(kw_only=True)
class C:
    class Meta:
        name = "c"

    any_element_or_x: list[int | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "x",
                    "type": int,
                    "namespace": "",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##any",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class D:
    class Meta:
        name = "d"

    any_element_or_z: list[int | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "z",
                    "type": int,
                    "namespace": "",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##any",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class E:
    class Meta:
        name = "e"

    any_element_or_y: list[int | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "y",
                    "type": int,
                    "namespace": "",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##any",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "a"

    choice: list[C | D | E | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "p",
                    "type": C,
                    "namespace": "",
                },
                {
                    "name": "q",
                    "type": D,
                    "namespace": "",
                },
                {
                    "name": "r",
                    "type": E,
                    "namespace": "",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##any",
                },
            ),
            "min_occurs": 3,
        },
    )
