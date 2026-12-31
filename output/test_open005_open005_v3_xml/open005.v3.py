from output.models.saxon_data.open.open005_xsd.open005 import Doc
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Doc(
    choice=[
        AnyElement(
            qname='{http://open.com/}extra',
            text='42'
        ),
        AnyElement(
            qname='{http://open.com/}extra',
            text='43'
        ),
        Doc.A(

        ),
        AnyElement(
            qname='{http://open.com/}extra',
            text='44'
        ),
    ]
)
