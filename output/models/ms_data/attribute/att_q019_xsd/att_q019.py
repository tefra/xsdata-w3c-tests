from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://xsdtesting"


@dataclass(kw_only=True)
class AttRef:
    class Meta:
        name = "attRef"

    aga1: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://xsdtesting",
        },
    )
    aga2: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://xsdtesting",
        },
    )
    imported_xsd_aga1: str | None = field(
        default=None,
        metadata={
            "name": "aga1",
            "type": "Attribute",
            "namespace": "http://importedXSD",
        },
    )
    imported_xsd_aga2: str | None = field(
        default=None,
        metadata={
            "name": "aga2",
            "type": "Attribute",
            "namespace": "http://importedXSD",
        },
    )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        namespace = "http://xsdtesting"

    elem: AttRef | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
