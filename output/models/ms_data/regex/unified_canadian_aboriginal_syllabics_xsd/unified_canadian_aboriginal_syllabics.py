from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    value: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"\p{IsUnifiedCanadianAboriginalSyllabics}+",
        },
    )
