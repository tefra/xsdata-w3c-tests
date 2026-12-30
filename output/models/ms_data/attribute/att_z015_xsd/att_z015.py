from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Base:
    class Meta:
        name = "base"

    a: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Derived(Base):
    class Meta:
        name = "derived"


@dataclass(kw_only=True)
class Doc(Derived):
    class Meta:
        name = "doc"
