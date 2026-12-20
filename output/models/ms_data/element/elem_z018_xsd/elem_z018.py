from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Signatures:
    class Meta:
        name = "signatures"

    w3_org_2000_09_xmldsig_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "http://www.w3.org/2000/09/xmldsig#",
        },
    )


@dataclass(kw_only=True)
class Yyy:
    class Meta:
        name = "yyy"

    zzz: Signatures = field(
        metadata={
            "wrapper": "zzz",
            "name": "signatures",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Zzz:
    class Meta:
        name = "zzz"

    signatures: Signatures = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Www:
    class Meta:
        name = "www"

    xxx: Yyy = field(
        metadata={
            "wrapper": "xxx",
            "name": "yyy",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Xxx:
    class Meta:
        name = "xxx"

    yyy: Zzz = field(
        metadata={
            "wrapper": "yyy",
            "name": "zzz",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Ttt:
    class Meta:
        name = "ttt"

    uuu: Www = field(
        metadata={
            "wrapper": "uuu",
            "name": "www",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Uuu:
    class Meta:
        name = "uuu"

    www: Xxx = field(
        metadata={
            "wrapper": "www",
            "name": "xxx",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Rrr:
    class Meta:
        name = "rrr"

    sss: Ttt = field(
        metadata={
            "wrapper": "sss",
            "name": "ttt",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Sss:
    class Meta:
        name = "sss"

    ttt: Uuu = field(
        metadata={
            "wrapper": "ttt",
            "name": "uuu",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Ppp:
    class Meta:
        name = "ppp"

    qqq: Rrr = field(
        metadata={
            "wrapper": "qqq",
            "name": "rrr",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Qqq:
    class Meta:
        name = "qqq"

    rrr: Sss = field(
        metadata={
            "wrapper": "rrr",
            "name": "sss",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Nnn:
    class Meta:
        name = "nnn"

    ooo: Ppp = field(
        metadata={
            "wrapper": "ooo",
            "name": "ppp",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Ooo:
    class Meta:
        name = "ooo"

    ppp: Qqq = field(
        metadata={
            "wrapper": "ppp",
            "name": "qqq",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Lll:
    class Meta:
        name = "lll"

    mmm: Nnn = field(
        metadata={
            "wrapper": "mmm",
            "name": "nnn",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Mmm:
    class Meta:
        name = "mmm"

    nnn: Ooo = field(
        metadata={
            "wrapper": "nnn",
            "name": "ooo",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Jjj:
    class Meta:
        name = "jjj"

    kkk: Lll = field(
        metadata={
            "wrapper": "kkk",
            "name": "lll",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Kkk:
    class Meta:
        name = "kkk"

    lll: Mmm = field(
        metadata={
            "wrapper": "lll",
            "name": "mmm",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Hhh:
    class Meta:
        name = "hhh"

    iii: Jjj = field(
        metadata={
            "wrapper": "iii",
            "name": "jjj",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Iii:
    class Meta:
        name = "iii"

    jjj: Kkk = field(
        metadata={
            "wrapper": "jjj",
            "name": "kkk",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Fff:
    class Meta:
        name = "fff"

    ggg: Hhh = field(
        metadata={
            "wrapper": "ggg",
            "name": "hhh",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Ggg:
    class Meta:
        name = "ggg"

    hhh: Iii = field(
        metadata={
            "wrapper": "hhh",
            "name": "iii",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Ddd:
    class Meta:
        name = "ddd"

    eee: Fff = field(
        metadata={
            "wrapper": "eee",
            "name": "fff",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Eee:
    class Meta:
        name = "eee"

    fff: Ggg = field(
        metadata={
            "wrapper": "fff",
            "name": "ggg",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Bbb:
    class Meta:
        name = "bbb"

    ccc: Ddd = field(
        metadata={
            "wrapper": "ccc",
            "name": "ddd",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Ccc:
    class Meta:
        name = "ccc"

    ddd: Eee = field(
        metadata={
            "wrapper": "ddd",
            "name": "eee",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Aaa:
    class Meta:
        name = "aaa"

    bbb: Ccc = field(
        metadata={
            "wrapper": "bbb",
            "name": "ccc",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    aaa: Bbb = field(
        metadata={
            "wrapper": "aaa",
            "name": "bbb",
            "type": "Element",
        }
    )
    w3_org_xml_1998_namespace_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
