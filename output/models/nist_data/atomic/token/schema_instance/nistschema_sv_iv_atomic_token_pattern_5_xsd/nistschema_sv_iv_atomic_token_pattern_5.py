from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-atomic-token-pattern-5-NS"


@dataclass(kw_only=True)
class NistschemaSvIvAtomicTokenPattern5:
    class Meta:
        name = "NISTSchema-SV-IV-atomic-token-pattern-5"
        namespace = "NISTSchema-SV-IV-atomic-token-pattern-5-NS"

    value: str = field(
        metadata={
            "pattern": r"^(?:\d{1,5}[\t\n\r ]([A-Z][a-z]{1,20}[\t\n\r ]){2}Street[\t\n\r ]([A-Z][a-z]{1,20}[\t\n\r ]){2},[\t\n\r ][A-Z]{2}[\t\n\r ]13926-1478)$",
        }
    )
