from output.models.saxon_data.cta.cta0001_xsd.cta0001 import Message
from output.models.saxon_data.cta.cta0001_xsd.cta0001 import MessageTypeKind


obj = Message(
    kind=MessageTypeKind.TIME,
    content=[
        '23:59:59',
    ]
)
