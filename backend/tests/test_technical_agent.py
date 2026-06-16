import numpy as np
import pandas as pd

from quantmind.agents.technical.agent import (
    TechnicalAnalysisAgent,
)
from quantmind.domain.agent_outputs import (
    TechnicalOutput,
)
from quantmind.domain.enums import (
    TradingSignal,
)


def create_sample_data():

    periods = 120

    close = np.linspace(
        100,
        150,
        periods,
    )

    return pd.DataFrame(
        {
            "open": close - 1,
            "high": close + 2,
            "low": close - 2,
            "close": close,
            "volume": np.full(
                periods,
                10000,
            ),
        }
    )


def test_agent_analysis():

    agent = TechnicalAnalysisAgent()

    result = agent.analyze(
        create_sample_data(),
    )

    assert (
        result.signal
        in TradingSignal
    )

    assert (
        0.0
        <= result.confidence
        <= 1.0
    )

    assert (
        len(result.votes)
        == 5
    )


def test_generate_output():

    agent = TechnicalAnalysisAgent()

    output = agent.generate_output(
        create_sample_data(),
    )

    assert isinstance(
        output,
        TechnicalOutput,
    )

    assert (
        output.signal
        in TradingSignal
    )


def test_health_check():

    agent = TechnicalAnalysisAgent()

    status = (
        agent.health_check()
    )

    assert (
        status["status"]
        == "healthy"
    )

    assert (
        status["agent"]
        == "technical_analysis"
    )
