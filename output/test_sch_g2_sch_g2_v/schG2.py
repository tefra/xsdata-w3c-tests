from output.models.ms_data.schema.sch_g2_a_xsd.sch_g1_c import E1 as E1_3
from output.models.ms_data.schema.sch_g2_a_xsd.sch_g2_a import E1
from output.models.ms_data.schema.sch_g2_a_xsd.sch_g2_a import Root
from output.models.ms_data.schema.sch_g2_a_xsd.sch_g2_b import E1 as E1_2


obj = Root(
    any_element=[
        E1(
            a1=123,
            a2=True
        ),
        E1_2(
            a1=True,
            a2=123
        ),
        E1_3(
            a1=123,
            a2=123
        ),
    ]
)
