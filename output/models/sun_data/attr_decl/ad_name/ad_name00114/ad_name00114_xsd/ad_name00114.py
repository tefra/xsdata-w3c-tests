from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "AttrDecl/name"


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "AttrDecl/name"

    aaaa: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bbb_b: int | None = field(
        default=None,
        metadata={
            "name": "bbbB",
            "type": "Attribute",
        },
    )
    cc_cc: int | None = field(
        default=None,
        metadata={
            "name": "ccCc",
            "type": "Attribute",
        },
    )
    dd_dd: int | None = field(
        default=None,
        metadata={
            "name": "ddDD",
            "type": "Attribute",
        },
    )
    e_eee: int | None = field(
        default=None,
        metadata={
            "name": "eEee",
            "type": "Attribute",
        },
    )
    f_ff_f: int | None = field(
        default=None,
        metadata={
            "name": "fFfF",
            "type": "Attribute",
        },
    )
    p_ppp: int | None = field(
        default=None,
        metadata={
            "name": "pPPp",
            "type": "Attribute",
        },
    )
    g_ggg: int | None = field(
        default=None,
        metadata={
            "name": "gGGG",
            "type": "Attribute",
        },
    )
    hhhh: int | None = field(
        default=None,
        metadata={
            "name": "Hhhh",
            "type": "Attribute",
        },
    )
    iii_i: int | None = field(
        default=None,
        metadata={
            "name": "IiiI",
            "type": "Attribute",
        },
    )
    jj_jj: int | None = field(
        default=None,
        metadata={
            "name": "JjJj",
            "type": "Attribute",
        },
    )
    kk_kk: int | None = field(
        default=None,
        metadata={
            "name": "KkKK",
            "type": "Attribute",
        },
    )
    llll: int | None = field(
        default=None,
        metadata={
            "name": "LLll",
            "type": "Attribute",
        },
    )
    mmm_m: int | None = field(
        default=None,
        metadata={
            "name": "MMmM",
            "type": "Attribute",
        },
    )
    nnnn: int | None = field(
        default=None,
        metadata={
            "name": "NNNn",
            "type": "Attribute",
        },
    )
    oooo: int | None = field(
        default=None,
        metadata={
            "name": "OOOO",
            "type": "Attribute",
        },
    )
    bbb0: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cc0c: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dd00: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    e0ee: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    f0f0: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    p00p: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    g000: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bbb: int | None = field(
        default=None,
        metadata={
            "name": "bbb_",
            "type": "Attribute",
        },
    )
    cc_c: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dd: int | None = field(
        default=None,
        metadata={
            "name": "dd__",
            "type": "Attribute",
        },
    )
    e_ee: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    f_f: int | None = field(
        default=None,
        metadata={
            "name": "f_f_",
            "type": "Attribute",
        },
    )
    p_p: int | None = field(
        default=None,
        metadata={
            "name": "p__p",
            "type": "Attribute",
        },
    )
    g: int | None = field(
        default=None,
        metadata={
            "name": "g___",
            "type": "Attribute",
        },
    )
    h111: int | None = field(
        default=None,
        metadata={
            "name": "H111",
            "type": "Attribute",
        },
    )
    i11_i: int | None = field(
        default=None,
        metadata={
            "name": "I11I",
            "type": "Attribute",
        },
    )
    j1_j1: int | None = field(
        default=None,
        metadata={
            "name": "J1J1",
            "type": "Attribute",
        },
    )
    k1_kk: int | None = field(
        default=None,
        metadata={
            "name": "K1KK",
            "type": "Attribute",
        },
    )
    ll11: int | None = field(
        default=None,
        metadata={
            "name": "LL11",
            "type": "Attribute",
        },
    )
    mm1_m: int | None = field(
        default=None,
        metadata={
            "name": "MM1M",
            "type": "Attribute",
        },
    )
    nnn1: int | None = field(
        default=None,
        metadata={
            "name": "NNN1",
            "type": "Attribute",
        },
    )
    h: int | None = field(
        default=None,
        metadata={
            "name": "H---",
            "type": "Attribute",
        },
    )
    i_i: int | None = field(
        default=None,
        metadata={
            "name": "I--I",
            "type": "Attribute",
        },
    )
    j_j: int | None = field(
        default=None,
        metadata={
            "name": "J-J-",
            "type": "Attribute",
        },
    )
    k_kk: int | None = field(
        default=None,
        metadata={
            "name": "K-KK",
            "type": "Attribute",
        },
    )
    ll: int | None = field(
        default=None,
        metadata={
            "name": "LL--",
            "type": "Attribute",
        },
    )
    mm_m: int | None = field(
        default=None,
        metadata={
            "name": "MM-M",
            "type": "Attribute",
        },
    )
    nnn: int | None = field(
        default=None,
        metadata={
            "name": "NNN-",
            "type": "Attribute",
        },
    )
