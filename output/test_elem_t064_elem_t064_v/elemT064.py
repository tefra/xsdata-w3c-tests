from output.models.ms_data.element.elem_t064_xsd.elem_t064 import A
from output.models.ms_data.element.elem_t064_xsd.elem_t064 import Root
from output.models.ms_data.element.elem_t064_xsd.elem_t064 import Sa3


obj = Root(
    choice=[
        Sa3(
            value=A.VALUE_1
        ),
    ]
)
