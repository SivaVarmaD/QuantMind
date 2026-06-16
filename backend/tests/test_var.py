import numpy as np
import pandas as pd
import pytest

from quantmind.risk_management.var import (
    expected_shortfall,
    historical_var,
    parametric_var,
)


@pytest.fixture
def sample_returns():

    np.random.seed(
        42,
    )

    return pd.Series(
        np.random.normal(
            loc=0.001,
            scale=0.02,
            size=1000,
        )
    )


def test_historical_var(
    sample_returns,
):

    result = (
        historical_var(
            returns=sample_returns,
            confidence_level=0.95,
            portfolio_value=100000,
        )
    )

    assert (
        result.value_at_risk
        > 0
    )

    assert (
        result.confidence_level
        == 0.95
    )


def test_parametric_var(
    sample_returns,
):

    result = (
        parametric_var(
            returns=sample_returns,
            confidence_level=0.95,
            portfolio_value=100000,
        )
    )

    assert (
        result.value_at_risk
        > 0
    )


def test_expected_shortfall(
    sample_returns,
):

    es = (
        expected_shortfall(
            returns=sample_returns,
            confidence_level=0.95,
            portfolio_value=100000,
        )
    )

    assert es > 0


def test_empty_returns():

    with pytest.raises(
        ValueError
    ):

        historical_var(
            returns=pd.Series(
                dtype=float,
            ),
        )


def test_invalid_confidence():

    with pytest.raises(
        ValueError
    ):

        historical_var(
            returns=pd.Series(
                [0.01, -0.02],
            ),
            confidence_level=1.5,
        )


def test_unsupported_confidence():

    with pytest.raises(
        ValueError
    ):

        parametric_var(
            returns=pd.Series(
                [0.01, -0.02],
            ),
            confidence_level=0.97,
        )
