from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class E2:
    class Meta:
        name = "e2"
        nillable = True

    e3: int | None = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    e1: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "process_contents": "skip",
        },
    )
