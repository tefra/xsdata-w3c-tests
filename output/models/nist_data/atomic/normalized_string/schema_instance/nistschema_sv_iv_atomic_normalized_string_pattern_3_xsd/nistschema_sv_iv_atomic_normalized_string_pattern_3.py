from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-atomic-normalizedString-pattern-3-NS"


@dataclass(kw_only=True)
class NistschemaSvIvAtomicNormalizedStringPattern3:
    class Meta:
        name = "NISTSchema-SV-IV-atomic-normalizedString-pattern-3"
        namespace = "NISTSchema-SV-IV-atomic-normalizedString-pattern-3-NS"

    value: str = field(
        metadata={
            "pattern": r"^(?:\d{1,5}[\t\n\r ]([A-Z][a-z]{1,20}[\t\n\r ]){4}Street[\t\n\r ]([A-Z][a-z]{1,20}[\t\n\r ]){3},[\t\n\r ][A-Z]{2}[\t\n\r ]12317)$",
        }
    )
