from output.models.ms_data.wildcards.test328873_xsd.test328873 import Sub3


obj = Sub3(
    other_attributes={
        '{a}att1': 'abc',
        '{b}att3': 'foo',
        '{x}att4': 'val',
    },
    local_b_c_attributes={
        'att2': 'bc',
        'att': 'a',
    }
)
