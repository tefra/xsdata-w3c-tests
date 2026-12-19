from __future__ import annotations

from dataclasses import dataclass, field

from output.models.ms_data.particles.particles_r029_xsd.particles_r029_imp import (
    ImpElem1,
)

__NAMESPACE__ = "http://xsdtesting"


@dataclass(kw_only=True)
class B:
    foo: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    foo_bar_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "foo bar",
        },
    )


@dataclass(kw_only=True)
class R:
    foo: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    imp_elem1: ImpElem1 | None = field(
        default=None,
        metadata={
            "name": "impElem1",
            "type": "Element",
            "namespace": "foo",
        },
    )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        namespace = "http://xsdtesting"

    elem: R | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
