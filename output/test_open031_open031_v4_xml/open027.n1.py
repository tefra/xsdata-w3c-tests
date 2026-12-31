from output.models.saxon_data.open.open031_xsd.open031 import B
from output.models.saxon_data.open.open031_xsd.open031 import Doc
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Doc(
    choice=[
        B.A(

        ),
        B.B(

        ),
        B.C(

        ),
        AnyElement(
            qname='{http://open.com/}extra',
            text='42'
        ),
        B.D(

        ),
    ]
)
