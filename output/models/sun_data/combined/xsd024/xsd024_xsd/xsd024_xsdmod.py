from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

__NAMESPACE__ = "http://foo.com"


class SimpleType(StrEnum):
    YES = "yes"
    NO = "no"


@dataclass(kw_only=True)
class ComplexType:
    class Meta:
        name = "complexType"

    root: Root | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://foo.com",
        },
    )
    att: SimpleType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://foo.com",
        },
    )


@dataclass(kw_only=True)
class Root(ComplexType):
    class Meta:
        name = "root"
        namespace = "http://foo.com"
