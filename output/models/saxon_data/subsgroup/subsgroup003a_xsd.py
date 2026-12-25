from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class ActionType:
    class Meta:
        target_namespace = "http://www.myexample.com/command"

    result: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ReadType(ActionType):
    class Meta:
        name = "readType"
        target_namespace = "http://www.myexample.com/actions/data"

    a: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PopupType(ActionType):
    class Meta:
        target_namespace = "http://www.myexample.com/actions/local"

    width: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    height: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    view: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Action(ActionType):
    class Meta:
        namespace = "http://www.myexample.com/command"


@dataclass(kw_only=True)
class Read(ReadType):
    class Meta:
        name = "read"
        namespace = "http://www.myexample.com/actions/data"


@dataclass(kw_only=True)
class Popup(PopupType):
    class Meta:
        name = "popup"
        namespace = "http://www.myexample.com/actions/local"


@dataclass(kw_only=True)
class Command:
    class Meta:
        namespace = "http://www.myexample.com/command"

    popup_or_read: list[Popup | Read] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "popup",
                    "type": Popup,
                    "namespace": "http://www.myexample.com/actions/local",
                },
                {
                    "name": "read",
                    "type": Read,
                    "namespace": "http://www.myexample.com/actions/data",
                },
            ),
            "min_occurs": 1,
        },
    )
