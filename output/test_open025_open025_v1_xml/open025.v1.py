from output.models.saxon_data.open.open025_xsd.open025 import Doc
from xsdata.formats.dataclass.models.generics import AnyElement
from xsdata.models.datatype import XmlDate


obj = Doc(
    local_element_or_i_or_d=[
        12,
        AnyElement(
            qname='j',
            text='banana'
        ),
        XmlDate(2008, 8, 8),
        42,
        AnyElement(
            qname='a',
            text='17'
        ),
    ]
)
