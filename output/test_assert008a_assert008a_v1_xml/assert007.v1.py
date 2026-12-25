from output.models.saxon_data.assert_pkg.assert008a_xsd.assert008a import Game
from output.models.saxon_data.assert_pkg.assert008a_xsd.assert008a import T1


obj = Game(
    white_or_black=[
        T1.White(
            value='e4'
        ),
        T1.Black(
            value='e5'
        ),
        T1.White(
            value='e3'
        ),
    ],
    result='draw'
)
