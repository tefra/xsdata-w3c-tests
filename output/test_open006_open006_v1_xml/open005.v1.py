from output.models.saxon_data.open.open006_xsd.open006 import Doc
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Doc(
    choice=[
        Doc.A(

        ),
        Doc.B(

        ),
        AnyElement(
            qname='{http://open.com/}extra',
            text='42'
        ),
        Doc.C(

        ),
    ]
)
