from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Base:
    class Meta:
        name = "base"

    att1: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    att2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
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
class Doc(Base):
    class Meta:
        name = "doc"
