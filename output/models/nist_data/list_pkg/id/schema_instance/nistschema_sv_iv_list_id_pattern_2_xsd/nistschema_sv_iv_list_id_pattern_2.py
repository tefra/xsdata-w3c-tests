from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-list-ID-pattern-2-NS"


@dataclass(kw_only=True)
class NistschemaSvIvListIdPattern2:
    class Meta:
        name = "NISTSchema-SV-IV-list-ID-pattern-2"
        namespace = "NISTSchema-SV-IV-list-ID-pattern-2-NS"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "pattern": r"[\i-[:]][\c-[:]]{5} [\i-[:]][\c-[:]]{36} [\i-[:]][\c-[:]]{42} [\i-[:]][\c-[:]]{37} [\i-[:]][\c-[:]]{23} [\i-[:]][\c-[:]]{20} [\i-[:]][\c-[:]]{4} [\i-[:]][\c-[:]]{36}",
            "tokens": True,
            "id": True,
        },
    )


@dataclass(kw_only=True)
class Out:
    class Meta:
        name = "out"
        namespace = "NISTSchema-SV-IV-list-ID-pattern-2-NS"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
