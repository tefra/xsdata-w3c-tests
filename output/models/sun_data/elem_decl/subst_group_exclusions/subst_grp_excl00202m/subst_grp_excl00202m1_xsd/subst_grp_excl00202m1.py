from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "ElemDecl/substGroupExclusions"


@dataclass(kw_only=True)
class HeadType:
    ear: object | None = field(
        default=None,
        metadata={
            "name": "Ear",
            "type": "Element",
            "namespace": "ElemDecl/substGroupExclusions",
        },
    )
    eye: object | None = field(
        default=None,
        metadata={
            "name": "Eye",
            "type": "Element",
            "namespace": "ElemDecl/substGroupExclusions",
        },
    )


@dataclass(kw_only=True)
class Head(HeadType):
    class Meta:
        namespace = "ElemDecl/substGroupExclusions"


@dataclass(kw_only=True)
class Member1(HeadType):
    class Meta:
        namespace = "ElemDecl/substGroupExclusions"


@dataclass(kw_only=True)
class Member3(HeadType):
    class Meta:
        namespace = "ElemDecl/substGroupExclusions"

    nose: object | None = field(
        default=None,
        metadata={
            "name": "Nose",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "ElemDecl/substGroupExclusions"

    member3_or_member1_or_head: list[Member3 | Member1 | Head] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Member3",
                    "type": Member3,
                },
                {
                    "name": "Member1",
                    "type": Member1,
                },
                {
                    "name": "Head",
                    "type": Head,
                },
            ),
            "min_occurs": 1,
        },
    )
