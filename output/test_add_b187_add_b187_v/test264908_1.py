from output.models.ms_data.additional.test264908_1_xsd.test264908_1 import T
from xsdata.formats.dataclass.models.generics import DerivedElement


obj = DerivedElement(
    qname='doc',
    value=T(
        blah='a'
    ),
    type='t'
)
