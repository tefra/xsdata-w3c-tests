from output.models.ms_data.particles.particles_q030_xsd.particles_q030 import Doc
from output.models.ms_data.particles.particles_q030_xsd.particles_q030 import R
from output.models.ms_data.particles.particles_q030_xsd.particles_q030_imp import E2
from output.models.ms_data.particles.particles_q030_xsd.particles_q030_imp2 import E2 as E2_2


obj = Doc(
    elem=R(
        foo='',
        e2=[
            E2(

            ),
            E2(

            ),
        ],
        bar_e2=[
            E2_2(

            ),
            E2_2(

            ),
        ]
    )
)
