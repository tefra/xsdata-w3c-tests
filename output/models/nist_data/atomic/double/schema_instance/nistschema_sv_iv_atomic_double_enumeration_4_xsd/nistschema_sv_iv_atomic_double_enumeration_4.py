from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

__NAMESPACE__ = "NISTSchema-SV-IV-atomic-double-enumeration-4-NS"


class NistschemaSvIvAtomicDoubleEnumeration4Type(Enum):
    VALUE_4_9_E_324 = 5e-324
    VALUE_1_9543492578327128_E_234 = 1.9543492578327128e-234
    VALUE_4_6337466732941437_E_144 = 4.6337466732941435e-144
    VALUE_4_2180257301126178_E_54 = 4.218025730112618e-54
    VALUE_2_0744434746534796_E36 = 2.0744434746534795e36
    VALUE_4_3411284761058989_E126 = 4.3411284761058987e126
    VALUE_3_4043189586904751_E216 = 3.404318958690475e216
    VALUE_1_7976931348623157_E308 = 1.7976931348623157e308


@dataclass(kw_only=True)
class NistschemaSvIvAtomicDoubleEnumeration4:
    class Meta:
        name = "NISTSchema-SV-IV-atomic-double-enumeration-4"
        namespace = "NISTSchema-SV-IV-atomic-double-enumeration-4-NS"

    value: NistschemaSvIvAtomicDoubleEnumeration4Type = field()
