from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "AttrDecl/name"


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "AttrDecl/name"

    str00_a: str | None = field(
        default=None,
        metadata={
            "name": "str00A⃐",
            "type": "Attribute",
        },
    )
    str10: str | None = field(
        default=None,
        metadata={
            "name": "str10-⃖",
            "type": "Attribute",
        },
    )
    str20: str | None = field(
        default=None,
        metadata={
            "name": "str20⃜",
            "type": "Attribute",
        },
    )
    str01_a: str | None = field(
        default=None,
        metadata={
            "name": "str01A⃡",
            "type": "Attribute",
        },
    )
    str02_a: str | None = field(
        default=None,
        metadata={
            "name": "str02A〪",
            "type": "Attribute",
        },
    )
    str12: str | None = field(
        default=None,
        metadata={
            "name": "str12-〬",
            "type": "Attribute",
        },
    )
    str22: str | None = field(
        default=None,
        metadata={
            "name": "str22〯",
            "type": "Attribute",
        },
    )
    str03_a: str | None = field(
        default=None,
        metadata={
            "name": "str03A゙",
            "type": "Attribute",
        },
    )
    str04_a: str | None = field(
        default=None,
        metadata={
            "name": "str04A゚",
            "type": "Attribute",
        },
    )
