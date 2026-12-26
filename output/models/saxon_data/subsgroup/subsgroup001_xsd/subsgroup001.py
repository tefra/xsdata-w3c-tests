from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class AppendixContent:
    class Meta:
        name = "appendixContent"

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
class ChapContent:
    class Meta:
        name = "chapContent"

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
class Para:
    class Meta:
        name = "para"

    value: str = field()


@dataclass(kw_only=True)
class Back:
    class Meta:
        name = "back"

    para: list[Para] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Body:
    class Meta:
        name = "body"

    para: list[Para] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    body: Body = field(
        metadata={
            "type": "Element",
        }
    )
    back: Back = field(
        metadata={
            "type": "Element",
        }
    )
