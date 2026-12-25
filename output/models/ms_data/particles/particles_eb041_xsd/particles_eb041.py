from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

__NAMESPACE__ = "foo"


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"

    foo: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    bar: FooBar | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )


@dataclass(kw_only=True)
class FooBar(Foo):
    class Meta:
        global_type = False

    bar: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )


@dataclass(kw_only=True)
class Root(Foo):
    class Meta:
        name = "root"
        namespace = "foo"
