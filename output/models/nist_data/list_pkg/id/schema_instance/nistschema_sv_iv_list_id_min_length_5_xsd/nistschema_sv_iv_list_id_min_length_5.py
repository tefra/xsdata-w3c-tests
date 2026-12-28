from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-list-ID-minLength-5-NS"


@dataclass(kw_only=True)
class NistschemaSvIvListIdMinLength5:
    class Meta:
        name = "NISTSchema-SV-IV-list-ID-minLength-5"
        namespace = "NISTSchema-SV-IV-list-ID-minLength-5-NS"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "min_length": 10,
            "tokens": True,
            "id": True,
        },
    )


@dataclass(kw_only=True)
class Out:
    class Meta:
        name = "out"
        namespace = "NISTSchema-SV-IV-list-ID-minLength-5-NS"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
