from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Bad:
    class Meta:
        name = "bad"


@dataclass(kw_only=True)
class Good:
    class Meta:
        name = "good"

    value: int = field()


@dataclass(kw_only=True)
class Perfect:
    class Meta:
        name = "perfect"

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
