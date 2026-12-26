from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://xsdtesting"


@dataclass(kw_only=True)
class Elem1:
    class Meta:
        name = "elem1"
        namespace = "http://xsdtesting"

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
class Elem2(Elem1):
    class Meta:
        name = "elem2"
        namespace = "http://xsdtesting"


@dataclass(kw_only=True)
class Elem3(Elem1):
    class Meta:
        name = "elem3"
        namespace = "http://xsdtesting"


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        namespace = "http://xsdtesting"

    elem3_or_elem2: Elem3 | Elem2 = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "elem3",
                    "type": Elem3,
                },
                {
                    "name": "elem2",
                    "type": Elem2,
                },
            ),
        }
    )
