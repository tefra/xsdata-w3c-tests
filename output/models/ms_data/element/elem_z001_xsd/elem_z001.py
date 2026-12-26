from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Uid:
    class Meta:
        name = "uid"
        nillable = True

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    any_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    uid: list[Uid | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "nillable": True,
        },
    )
