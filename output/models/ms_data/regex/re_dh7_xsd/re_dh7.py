from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    id_or_elem: list[Doc.Id | str] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ID",
                    "type": ForwardRef("Doc.Id"),
                    "namespace": "",
                    "max_occurs": 2,
                },
                {
                    "name": "elem",
                    "type": str,
                    "namespace": "",
                    "pattern": r"^(?:[\-.0-:A-Z_a-z\xb7\xc0-\xd6\xd8-\xf6\xf8-\u037d\u037f-\u1fff\u200c\u200d\u203f\u2040\u2070-\u218f\u2c00-\u2fef\u3001-\ud7ff\uf900-\ufdcf\ufdf0-\ufffd\U00010000-\U000effff][\-.0-:A-Z_a-z\xb7\xc0-\xd6\xd8-\xf6\xf8-\u037d\u037f-\u1fff\u200c\u200d\u203f\u2040\u2070-\u218f\u2c00-\u2fef\u3001-\ud7ff\uf900-\ufdcf\ufdf0-\ufffd\U00010000-\U000effff\d]*)$",
                    "idref": True,
                },
            ),
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class Id:
        att: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "id": True,
            },
        )
