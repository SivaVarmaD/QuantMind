from quantmind.agents.macro.agent import (
    MacroeconomicAnalysisAgent,
)

from quantmind.agents.macro.schemas import (
    MacroSnapshot,
)

from quantmind.domain.agent_outputs import (
    MacroOutput,
)

from quantmind.domain.enums import (
    Outlook,
)


def bullish_snapshot() -> MacroSnapshot:

    return MacroSnapshot(
        interest_rate=2.0,
        inflation_rate=3.0,
        gdp_growth=4.0,
        unemployment_rate=3.5,
        commodity_change_pct=5.0,
        currency_strength_index=70.0,
    )


def bearish_snapshot() -> MacroSnapshot:

    return MacroSnapshot(
        interest_rate=7.0,
        inflation_rate=8.0,
        gdp_growth=-1.0,
        unemployment_rate=8.5,
        commodity_change_pct=15.0,
        currency_strength_index=25.0,
    )


def mixed_snapshot() -> MacroSnapshot:

    return MacroSnapshot(
        interest_rate=4.0,
        inflation_rate=2.5,
        gdp_growth=2.0,
        unemployment_rate=5.0,
        commodity_change_pct=4.0,
        currency_strength_index=45.0,
    )


def test_bullish_macro_analysis():

    agent = (
        MacroeconomicAnalysisAgent()
    )

    recommendation = (
        agent.analyze(
            bullish_snapshot(),
        )
    )

    assert (
        recommendation.outlook
        ==
        Outlook.BULLISH
    )

    assert (
        recommendation.confidence
        > 0.5
    )

    assert (
        len(
            recommendation.metrics
        )
        == 6
    )


def test_bearish_macro_analysis():

    agent = (
        MacroeconomicAnalysisAgent()
    )

    recommendation = (
        agent.analyze(
            bearish_snapshot(),
        )
    )

    assert (
        recommendation.outlook
        ==
        Outlook.BEARISH
    )

    assert (
        recommendation.confidence
        > 0.5
    )


def test_mixed_macro_analysis():

    agent = (
        MacroeconomicAnalysisAgent()
    )

    recommendation = (
        agent.analyze(
            mixed_snapshot(),
        )
    )

    assert (
        recommendation.outlook
        in Outlook
    )

    assert (
        0.0
        <= recommendation.confidence
        <= 1.0
    )


def test_generate_output():

    agent = (
        MacroeconomicAnalysisAgent()
    )

    output = (
        agent.generate_output(
            bullish_snapshot(),
        )
    )

    assert isinstance(
        output,
        MacroOutput,
    )

    assert (
        output.outlook
        ==
        Outlook.BULLISH
    )


def test_health_check():

    agent = (
        MacroeconomicAnalysisAgent()
    )

    status = (
        agent.health_check()
    )

    assert (
        status["status"]
        == "healthy"
    )

    assert (
        status["agent"]
        ==
        "macroeconomic_analysis"
    )


def test_macro_explanation():

    agent = (
        MacroeconomicAnalysisAgent()
    )

    recommendation = (
        agent.analyze(
            bullish_snapshot(),
        )
    )

    assert (
        "Bullish indicators"
        in recommendation.explanation
    )

    assert (
        "Bearish indicators"
        in recommendation.explanation
    )


def test_metric_explanations():

    agent = (
        MacroeconomicAnalysisAgent()
    )

    recommendation = (
        agent.analyze(
            bullish_snapshot(),
        )
    )

    for metric in (
        recommendation.metrics
    ):

        assert (
            len(
                metric.explanation
            )
            > 0
        )


def test_confidence_bounds():

    agent = (
        MacroeconomicAnalysisAgent()
    )

    recommendation = (
        agent.analyze(
            mixed_snapshot(),
        )
    )

    assert (
        recommendation.confidence
        >= 0.0
    )

    assert (
        recommendation.confidence
        <= 1.0
    )
