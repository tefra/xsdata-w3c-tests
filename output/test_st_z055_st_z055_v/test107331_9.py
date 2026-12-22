from output.models.ms_data.simple_type.test107331_e_xsd.test107331_e import Item
from output.models.ms_data.simple_type.test107331_e_xsd.test107331_e import Root


obj = Root(
    choice=[
        Item(
            value='1234567'
        ),
        Item(
            value='abcdefgh'
        ),
        Item(
            value='1.2 3.4 0.9'
        ),
        Item(
            value='this is a string'
        ),
    ]
)
