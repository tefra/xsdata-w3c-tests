from output.models.ms_data.element.elem_z001_xsd.elem_z001 import Root
from output.models.ms_data.element.elem_z001_xsd.elem_z001 import Uid


obj = Root(
    uid=[
        Uid(
            any_attributes={
                '{http://www.w3.org/2001/XMLSchema-instance}nil': 'true',
                '{http://www.w3.org/2001/XMLSchema-instance}type': '{http://www.w3.org/2001/XMLSchema}string',
            }
        ),
        Uid(
            any_attributes={
                '{http://www.w3.org/2001/XMLSchema-instance}nil': 'true',
            }
        ),
    ]
)
