from output.models.ms_data.wildcards.wild_g006_xsd.wild_g006 import Foo
from output.models.ms_data.wildcards.wild_g006_xsd.wild_g006_inc import Bar


obj = Foo(
    local_element=Bar(
        value='foo bar'
    )
)
