from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Ids:
    class Meta:
        name = "ids"

    id1: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    id2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    multiple_ids: Root.MultipleIds = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )

    @dataclass(kw_only=True)
    class MultipleIds(Ids):
        idref1: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "idref": True,
            },
        )
        idref2: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "idref": True,
            },
        )
