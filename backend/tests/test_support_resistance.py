import pandas as pd

from quantmind.agents.technical.support_resistance import (
    detect_support_resistance,
)


def test_detect_support_resistance():

    data = pd.DataFrame(
        {
            "open": [
                10,
                11,
                10,
                12,
                11,
                13,
                12,
            ],
            "high": [
                12,
                13,
                12,
                15,
                14,
                16,
                15,
            ],
            "low": [
                8,
                9,
                7,
                10,
                9,
                11,
                10,
            ],
            "close": [
                11,
                12,
                11,
                14,
                13,
                15,
                14,
            ],
            "volume": [
                1000,
                1000,
                1000,
                1000,
                1000,
                1000,
                1000,
            ],
        }
    )

    output = (
        detect_support_resistance(
            data
        )
    )

    assert (
        isinstance(
            output.supports,
            list,
        )
    )

    assert (
        isinstance(
            output.resistances,
            list,
        )
    )


def test_support_resistance_small_dataset():

    data = pd.DataFrame(
        {
            "open": [1, 2, 3],
            "high": [2, 3, 4],
            "low": [0, 1, 2],
            "close": [1, 2, 3],
            "volume": [
                100,
                100,
                100,
            ],
        }
    )

    try:

        detect_support_resistance(
            data
        )

        assert False

    except ValueError:

        assert True
