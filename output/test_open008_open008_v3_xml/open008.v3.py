from output.models.saxon_data.open.open008_xsd.open008 import Doc
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Doc(
    choice=[
        AnyElement(
            qname='{http://open.com/}extra',
            text='42'
        ),
        Doc.C(

        ),
        AnyElement(
            qname='{http://open.com/}extra',
            text='42'
        ),
        Doc.A(

        ),
        Doc.B(

        ),
        AnyElement(
            qname='{http://open.com/}extra',
            text='42'
        ),
        Doc.A(

        ),
    ]
)
