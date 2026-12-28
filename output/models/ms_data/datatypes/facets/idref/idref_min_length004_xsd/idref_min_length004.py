from __future__ import annotations

from dataclasses import dataclass, field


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
        attr_test: str | None = field(
            default=None,
            metadata={
                "name": "attrTest",
                "type": "Attribute",
                "min_length": 4,
                "max_length": 6,
                "idref": True,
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
