from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-list-unsignedShort-pattern-2-NS"


@dataclass(kw_only=True)
class NistschemaSvIvListUnsignedShortPattern2:
    class Meta:
        name = "NISTSchema-SV-IV-list-unsignedShort-pattern-2"
        namespace = "NISTSchema-SV-IV-list-unsignedShort-pattern-2-NS"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "pattern": r"^(?:\d{1} \d{2} \d{3} \d{4} \d{5} \d{1} \d{2} \d{3})$",
            "tokens": True,
        },
    )
