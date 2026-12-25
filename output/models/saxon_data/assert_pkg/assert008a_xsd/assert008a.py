from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

__NAMESPACE__ = "http://chess/ns/"


@dataclass(kw_only=True)
class T1:
    class Meta:
        name = "t1"

    white_or_black: list[T1.White | T1.Black] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "white",
                    "type": ForwardRef("T1.White"),
                    "namespace": "http://chess/ns/",
                },
                {
                    "name": "black",
                    "type": ForwardRef("T1.Black"),
                    "namespace": "http://chess/ns/",
                },
            ),
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class White:
        value: str = field()

    @dataclass(kw_only=True)
    class Black:
        value: str = field()


@dataclass(kw_only=True)
class T2(T1):
    class Meta:
        name = "t2"


@dataclass(kw_only=True)
class T3(T2):
    class Meta:
        name = "t3"

    result: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://chess/ns/",
        }
    )


@dataclass(kw_only=True)
class Game(T3):
    class Meta:
        name = "game"
        namespace = "http://chess/ns/"
