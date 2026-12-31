from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate


@dataclass(kw_only=True)
class T:
    local_element_or_i_or_d: list[int | XmlDate | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "i",
                    "type": int,
                    "namespace": "",
                },
                {
                    "name": "d",
                    "type": XmlDate,
                    "namespace": "",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##local",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class Doc(T):
    class Meta:
        name = "doc"
