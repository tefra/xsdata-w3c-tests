from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-atomic-ID-maxLength-4-NS"


@dataclass(kw_only=True)
class NistschemaSvIvAtomicIdMaxLength4:
    class Meta:
        name = "NISTSchema-SV-IV-atomic-ID-maxLength-4"
        namespace = "NISTSchema-SV-IV-atomic-ID-maxLength-4-NS"

    value: str = field(
        metadata={
            "max_length": 22,
            "id": True,
        }
    )


@dataclass(kw_only=True)
class Out:
    class Meta:
        name = "out"
        namespace = "NISTSchema-SV-IV-atomic-ID-maxLength-4-NS"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
