from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://xstest-tns/ibms3_3_6_v04"


@dataclass(kw_only=True)
class Elem0:
    class Meta:
        name = "elem0"
        namespace = "http://xstest-tns/ibms3_3_6_v04"

    value: str = field()


@dataclass(kw_only=True)
class Elem1:
    class Meta:
        name = "elem1"
        namespace = "http://xstest-tns/ibms3_3_6_v04"

    value: str = field()


@dataclass(kw_only=True)
class Elem2:
    class Meta:
        name = "elem2"
        namespace = "http://xstest-tns/ibms3_3_6_v04"

    value: str = field()


@dataclass(kw_only=True)
class Elem3:
    class Meta:
        name = "elem3"
        namespace = "http://xstest-tns/ibms3_3_6_v04"

    value: str = field()


@dataclass(kw_only=True)
class RootType:
    class Meta:
        name = "rootType"

    elem0_or_elem3: list[Elem0 | Elem3] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "elem0",
                    "type": Elem0,
                    "namespace": "http://xstest-tns/ibms3_3_6_v04",
                },
                {
                    "name": "elem3",
                    "type": Elem3,
                    "namespace": "http://xstest-tns/ibms3_3_6_v04",
                    "max_occurs": 2,
                },
            ),
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
    elem1: Elem1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://xstest-tns/ibms3_3_6_v04",
        },
    )


@dataclass(kw_only=True)
class Root(RootType):
    class Meta:
        name = "root"
        namespace = "http://xstest-tns/ibms3_3_6_v04"
