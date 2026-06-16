import numpy as np
import pandas as pd

from quantmind.domain.agent_outputs import (
    RiskOutput,
)

from quantmind.domain.enums import (
    RiskLevel,
)

from quantmind.risk_management.agent import (
    RiskManagementAgent,
)

from quantmind.risk_management.schemas import (
    RiskInput,
)


def create_risk_input() -> RiskInput:

    return RiskInput(
        portfolio_value=100_000,
        available_cash=50_000,
        asset_price=100,
        annualized_volatility=0.20,
        max_portfolio_risk_pct=0.02,
        stop_loss_pct=0.05,
        current_exposure_pct=0.10,
    )


def create_returns() -> pd.Series:

    np.random.seed(
        42,
    )

    return pd.Series(
        np.random.normal(
            loc=0.001,
            scale=0.02,
            size=252,
        )
    )


def create_portfolio_history() -> list[float]:

    return [
        100_000,
        105_000,
        102_000,
        110_000,
        108_000,
        115_000,
        112_000,
    ]


def create_weights() -> list[float]:

    return [
        0.25,
        0.25,
        0.25,
        0.25,
    ]


def create_sectors() -> list[str]:

    return [
        "Technology",
        "Healthcare",
        "Energy",
        "Financials",
    ]


def test_analyze_returns_recommendation():

    agent = (
        RiskManagementAgent()
    )

    recommendation = (
        agent.analyze(
            risk_input=(
                create_risk_input()
            ),
            returns=(
                create_returns()
            ),
            portfolio_history=(
                create_portfolio_history()
            ),
            portfolio_weights=(
                create_weights()
            ),
            sectors=(
                create_sectors()
            ),
        )
    )

    assert (
        recommendation.risk_level
        in RiskLevel
    )

    assert (
        recommendation
        .allocation_suggestion
        >= 0
    )

    assert (
        recommendation
        .position_size
        .recommended_shares
        > 0
    )

    assert (
        recommendation
        .var
        .value_at_risk
        > 0
    )


def test_generate_output():

    agent = (
        RiskManagementAgent()
    )

    output = (
        agent.generate_output(
            risk_input=(
                create_risk_input()
            ),
            returns=(
                create_returns()
            ),
        )
    )

    assert isinstance(
        output,
        RiskOutput,
    )

    assert (
        output.risk_level
        in RiskLevel
    )


def test_health_check():

    agent = (
        RiskManagementAgent()
    )

    health = (
        agent.health_check()
    )

    assert (
        health["status"]
        == "healthy"
    )

    assert (
        health["agent"]
        == "risk_management"
    )


def test_high_risk_scenario():

    agent = (
        RiskManagementAgent()
    )

    risk_input = RiskInput(
        portfolio_value=100_000,
        available_cash=20_000,
        asset_price=100,
        annualized_volatility=0.60,
        max_portfolio_risk_pct=0.02,
        stop_loss_pct=0.05,
        current_exposure_pct=0.24,
    )

    recommendation = (
        agent.analyze(
            risk_input=risk_input,
            returns=create_returns(),
            portfolio_history=[
                100_000,
                120_000,
                85_000,
            ],
            portfolio_weights=[
                0.80,
                0.20,
            ],
            sectors=[
                "Technology",
                "Technology",
            ],
        )
    )

    assert (
        recommendation.risk_level
        in {
            RiskLevel.MEDIUM,
            RiskLevel.HIGH,
        }
    )


def test_explanation_present():

    agent = (
        RiskManagementAgent()
    )

    recommendation = (
        agent.analyze(
            risk_input=(
                create_risk_input()
            ),
            returns=(
                create_returns()
            ),
        )
    )

    assert (
        len(
            recommendation
            .explanation
        )
        > 0
    )

    assert (
        "VaR="
        in recommendation
        .explanation
    )


def test_position_size_present():

    agent = (
        RiskManagementAgent()
    )

    recommendation = (
        agent.analyze(
            risk_input=(
                create_risk_input()
            ),
            returns=(
                create_returns()
            ),
        )
    )

    assert (
        recommendation
        .position_size
        .capital_required
        > 0
    )

    assert (
        recommendation
        .position_size
        .risk_per_share
        > 0
    )


def test_var_present():

    agent = (
        RiskManagementAgent()
    )

    recommendation = (
        agent.analyze(
            risk_input=(
                create_risk_input()
            ),
            returns=(
                create_returns()
            ),
        )
    )

    assert (
        recommendation
        .var
        .confidence_level
        == 0.95
    )

    assert (
        recommendation
        .var
        .holding_period_days
        == 1
    )
