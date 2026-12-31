from output.models.ibm_data.valid.s3_4_1.s3_4_1v08_xsd.s3_4_1v08 import D
from output.models.ibm_data.valid.s3_4_1.s3_4_1v08_xsd.s3_4_1v08 import Root
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Root(
    p=D(
        choice=[
            D.X(
                value=1
            ),
            AnyElement(
                qname='asd',
                text='asd'
            ),
            D.Y(
                value=2
            ),
            D.Z(
                value=0
            ),
        ]
    )
)
