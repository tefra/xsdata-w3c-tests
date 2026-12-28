from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-atomic-ID-minLength-5-NS"


@dataclass(kw_only=True)
class NistschemaSvIvAtomicIdMinLength5:
    class Meta:
        name = "NISTSchema-SV-IV-atomic-ID-minLength-5"
        namespace = "NISTSchema-SV-IV-atomic-ID-minLength-5-NS"

    value: str = field(
        metadata={
            "min_length": 64,
            "id": True,
        }
    )


@dataclass(kw_only=True)
class Out:
    class Meta:
        name = "out"
        namespace = "NISTSchema-SV-IV-atomic-ID-minLength-5-NS"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
