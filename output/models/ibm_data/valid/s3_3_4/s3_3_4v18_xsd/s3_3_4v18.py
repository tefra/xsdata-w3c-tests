from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    union_of_ids: int | bool | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    idref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )
