from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "tokens": True,
            "id": True,
        },
    )
    idref_attr: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )


@dataclass(kw_only=True)
class Wrapper:
    class Meta:
        name = "wrapper"

    root: Root = field(
        metadata={
            "type": "Element",
        }
    )
