from output.models.ibm_data.valid.s3_4_1.s3_4_1v10_xsd.s3_4_1v10 import C
from output.models.ibm_data.valid.s3_4_1.s3_4_1v10_xsd.s3_4_1v10 import D
from output.models.ibm_data.valid.s3_4_1.s3_4_1v10_xsd.s3_4_1v10 import Root
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Root(
    p=D(
        any_element_or_x_or_y=[
            AnyElement(
                qname='qwe',
                text='asd'
            ),
            C.X(
                value=1
            ),
            C.Y(
                value=2
            ),
        ],
        z=0
    )
)
