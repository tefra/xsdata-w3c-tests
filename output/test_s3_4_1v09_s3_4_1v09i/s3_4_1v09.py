from output.models.ibm_data.valid.s3_4_1.s3_4_1v09_xsd.s3_4_1v09 import C
from output.models.ibm_data.valid.s3_4_1.s3_4_1v09_xsd.s3_4_1v09 import D
from output.models.ibm_data.valid.s3_4_1.s3_4_1v09_xsd.s3_4_1v09 import Root


obj = Root(
    p=D(
        any_element_or_x_or_y=[
            C.X(
                value=1
            ),
            C.Y(
                value=2
            ),
        ]
    )
)
