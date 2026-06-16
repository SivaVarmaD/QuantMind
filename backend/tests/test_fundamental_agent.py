from quantmind.agents.fundamental.agent import (
    FundamentalAnalysisAgent,
)

from quantmind.agents.fundamental.schemas import (
    FinancialSnapshot,
)

from quantmind.domain.agent_outputs import (
    FundamentalOutput,
)


def sample_snapshot():

    return FinancialSnapshot(
        revenue_current=1200,
        revenue_previous=1000,
        net_income_current=200,
        net_income_previous=150,
        operating_income=250,
        free_cash_flow=180,
        total_debt=400,
        shareholders_equity=1000,
        total_assets=1800,
        earnings_per_share=5,
        share_price=80,
        guidance_change_pct=5,
    )


def test_agent_analysis():

    agent = (
        FundamentalAnalysisAgent()
    )

    result = (
        agent.analyze(
            sample_snapshot(),
        )
    )

    assert (
        0
        <= result.score
        <= 100
    )

    assert (
        len(
            result.metrics
        )
        == 7
    )


def test_generate_output():

    agent = (
        FundamentalAnalysisAgent()
    )

    output = (
        agent.generate_output(
            sample_snapshot(),
        )
    )

    assert isinstance(
        output,
        FundamentalOutput,
    )


def test_health_check():

    agent = (
        FundamentalAnalysisAgent()
    )

    health = (
        agent.health_check()
    )

    assert (
        health["status"]
        == "healthy"
    )
