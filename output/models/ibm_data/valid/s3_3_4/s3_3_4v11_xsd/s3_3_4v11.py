from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    union_of_ids: list[int | str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "empty_value": "asd",
            "min_occurs": 1,
            "id": True,
        },
    )
    idref: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
            "idref": True,
        }
    )
