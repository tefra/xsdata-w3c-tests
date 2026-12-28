from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-atomic-ID-minLength-3-NS"


@dataclass(kw_only=True)
class NistschemaSvIvAtomicIdMinLength3:
    class Meta:
        name = "NISTSchema-SV-IV-atomic-ID-minLength-3"
        namespace = "NISTSchema-SV-IV-atomic-ID-minLength-3-NS"

    value: str = field(
        metadata={
            "min_length": 58,
            "id": True,
        }
    )


@dataclass(kw_only=True)
class Out:
    class Meta:
        name = "out"
        namespace = "NISTSchema-SV-IV-atomic-ID-minLength-3-NS"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
