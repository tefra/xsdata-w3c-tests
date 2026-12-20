from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Bar:
    class Meta:
        name = "bar"

    child: object | None = field(
        default=None,
        metadata={
            "wrapper": "child",
            "name": "e1",
            "type": "Element",
            "namespace": "",
        },
    )


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"

    e1: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )


@dataclass(kw_only=True)
class Doc(Bar):
    class Meta:
        name = "doc"
