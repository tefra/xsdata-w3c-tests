from output.models.ms_data.wildcards.wild_g010_xsd.wild_g010 import Foo
from output.models.ms_data.wildcards.wild_g010_xsd.wild_g010a_imp import Bar
from output.models.ms_data.wildcards.wild_g010_xsd.wild_g010b_imp import Foo as Foo_2
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Foo(
    local_w3_org_1999_xhtml_element=[
        Bar(
            any_element=AnyElement(
                text='test'
            )
        ),
        Foo_2(
            any_element=AnyElement(
                text='test'
            )
        ),
        Bar(
            any_element=AnyElement(
                text='test'
            )
        ),
        Foo_2(
            any_element=AnyElement(
                text='test'
            )
        ),
        Bar(
            any_element=AnyElement(
                text='test'
            )
        ),
        Foo_2(
            any_element=AnyElement(
                text='test'
            )
        ),
        Bar(
            any_element=AnyElement(
                text='test'
            )
        ),
        Foo_2(
            any_element=AnyElement(
                text='test'
            )
        ),
        Bar(
            any_element=AnyElement(
                text='test'
            )
        ),
        Foo_2(
            any_element=AnyElement(
                text='test'
            )
        ),
    ]
)
