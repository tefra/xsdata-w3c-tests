from output.models.ms_data.simple_type.test107331_e_xsd.test107331_e import A
from output.models.ms_data.simple_type.test107331_e_xsd.test107331_e import B
from output.models.ms_data.simple_type.test107331_e_xsd.test107331_e import C
from output.models.ms_data.simple_type.test107331_e_xsd.test107331_e import Ct4State
from output.models.ms_data.simple_type.test107331_e_xsd.test107331_e import Root


obj = Root(
    choice=[
        A(
            value='123456'
        ),
        A(
            value='abcdefgh'
        ),
        B(
            value='1.2 3.4 0.9'
        ),
        C(
            value='this is a string',
            name='name',
            type_value=1,
            state=Ct4State.VALUE_1
        ),
    ]
)
