from output.models.saxon_data.wild.wild074_xsd.wild074 import A1
from output.models.saxon_data.wild.wild074_xsd.wild074 import Root
from output.models.saxon_data.wild.wild074_xsd.wild074 import Zing
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Root(
    choice=[
        A1(
            value=''
        ),
        AnyElement(
            qname='zizz',
            text=''
        ),
        Zing.B(
            value=''
        ),
        Zing.C(
            value=''
        ),
        AnyElement(
            qname='d',
            text=''
        ),
        AnyElement(
            qname='e',
            text=''
        ),
    ]
)
