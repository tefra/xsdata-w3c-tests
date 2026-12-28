from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    r: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
            "max_occurs": 10,
            "pattern": r"^(?:Chapter[\t\n\r ]{0,2}[^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f])$",
        },
    )
