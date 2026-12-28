from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-atomic-ID-pattern-2-NS"


@dataclass(kw_only=True)
class NistschemaSvIvAtomicIdPattern2:
    class Meta:
        name = "NISTSchema-SV-IV-atomic-ID-pattern-2"
        namespace = "NISTSchema-SV-IV-atomic-ID-pattern-2-NS"

    value: str = field(
        metadata={
            "pattern": r"[\i-[:]][\c-[:]]{55}",
            "id": True,
        }
    )


@dataclass(kw_only=True)
class Out:
    class Meta:
        name = "out"
        namespace = "NISTSchema-SV-IV-atomic-ID-pattern-2-NS"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
