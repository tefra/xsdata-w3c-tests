from __future__ import annotations

from dataclasses import dataclass, field

from output.models.saxon_data.wild.wild053_xsd.wild053imp import Zing


@dataclass(kw_only=True)
class Zang:
    class Meta:
        name = "zang"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    any_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class Root(Zing):
    class Meta:
        name = "root"
