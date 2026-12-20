from output.models.ms_data.element.elem_t067_xsd.elem_t067 import A
from output.models.ms_data.element.elem_t067_xsd.elem_t067 import Root
from output.models.ms_data.element.elem_t067_xsd.elem_t067 import Sa3


obj = Root(
    choice=[
        Sa3(
            value=A.VALUE_1
        ),
    ]
)
