from output.models.ms_data.schema.sch_e4_xsd.sch_e4 import Foo


obj = Foo(
    any_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'ns-a schE4.xsd',
    }
)
