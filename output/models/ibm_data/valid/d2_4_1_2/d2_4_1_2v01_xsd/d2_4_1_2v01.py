from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://xstest-tns/schema11_D2_4_1_2"


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "http://xstest-tns/schema11_D2_4_1_2"

    list_value: list[list[str]] = field(
        default_factory=list,
        metadata={
            "name": "List",
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
            "min_length": 2,
            "max_length": 6,
            "pattern": r"^(?:123 (\d+[\t\n\r ])*456)$",
            "tokens": True,
        },
    )
