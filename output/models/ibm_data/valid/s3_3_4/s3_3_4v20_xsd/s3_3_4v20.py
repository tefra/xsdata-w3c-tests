from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    idref_element: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
            "idref": True,
        },
    )
    union_of_ids_attr1: int | bool | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    union_of_ids_attr2: int | bool | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    union_of_ids_attr3: int | bool | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
