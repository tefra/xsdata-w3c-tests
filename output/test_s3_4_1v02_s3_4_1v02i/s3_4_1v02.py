from output.models.ibm_data.valid.s3_4_1.s3_4_1v02_xsd.s3_4_1v02 import C
from output.models.ibm_data.valid.s3_4_1.s3_4_1v02_xsd.s3_4_1v02 import D
from output.models.ibm_data.valid.s3_4_1.s3_4_1v02_xsd.s3_4_1v02 import E
from output.models.ibm_data.valid.s3_4_1.s3_4_1v02_xsd.s3_4_1v02 import Root
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Root(
    choice=[
        C(
            any_element_or_x=[
                1,
                AnyElement(
                    qname='qwe',
                    text='s'
                ),
            ]
        ),
        D(
            any_element_or_z=[
                AnyElement(
                    qname='wer',
                    text='',
                    children=[
                        AnyElement(
                            qname='g',
                            text='123'
                        ),
                    ]
                ),
                2,
            ]
        ),
        E(
            any_element_or_y=[
                AnyElement(
                    qname='lj',
                    text='we'
                ),
                1,
            ]
        ),
    ]
)
