from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class FooAttrTest(StrEnum):
    FOO = "foo"
    FOO123 = "foo123"
    FU1 = "fu1"


@dataclass(kw_only=True)
class FooType:
    class Meta:
        name = "fooType"

    foo: FooType.Foo = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )

    @dataclass(kw_only=True)
    class Foo:
        value: str = field()
        attr_test: FooAttrTest | None = field(
            default=None,
            metadata={
                "name": "attrTest",
                "type": "Attribute",
            },
        )
        id_attr: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "id": True,
            },
        )


@dataclass(kw_only=True)
class Test(FooType):
    class Meta:
        name = "test"
