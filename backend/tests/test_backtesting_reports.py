from quantmind.backtesting.reports import (
    BacktestReportGenerator,
)

from quantmind.backtesting.schemas import (
    BacktestResult,
    PerformanceMetrics,
)


def create_result():

    from datetime import datetime

    from quantmind.backtesting.schemas import (
        PortfolioSnapshot,
        Trade,
    )

    metrics = PerformanceMetrics(
        sharpe_ratio=1.5,
        sortino_ratio=1.8,
        maximum_drawdown=0.10,
        cagr=0.15,
        win_rate=0.60,
        volatility=0.18,
        alpha=0.03,
        beta=0.95,
    )

    trades = [
        Trade(
            timestamp=datetime(
                2024,
                1,
                1,
            ),
            symbol="AAPL",
            side="BUY",
            quantity=10,
            price=100,
            transaction_cost=1,
            slippage_cost=0.5,
        ),
        Trade(
            timestamp=datetime(
                2024,
                2,
                1,
            ),
            symbol="AAPL",
            side="SELL",
            quantity=10,
            price=110,
            transaction_cost=1,
            slippage_cost=0.5,
        ),
    ]

    history = [
        PortfolioSnapshot(
            timestamp=datetime(
                2024,
                1,
                1,
            ),
            cash=90_000,
            positions_value=10_000,
            total_equity=100_000,
        ),
        PortfolioSnapshot(
            timestamp=datetime(
                2024,
                2,
                1,
            ),
            cash=101_000,
            positions_value=0,
            total_equity=101_000,
        ),
    ]

    return BacktestResult(
        trades=trades,
        portfolio_history=history,
        metrics=metrics,
        total_return=0.01,
    )


def test_summary():

    generator = (
        BacktestReportGenerator()
    )

    report = (
        generator.generate_summary(
            create_result(),
        )
    )

    assert (
        report[
            "sharpe_ratio"
        ]
        == 1.5
    )


def test_trade_analysis():

    generator = (
        BacktestReportGenerator()
    )

    report = (
        generator.generate_trade_analysis(
            create_result(),
        )
    )

    assert (
        report["buy_trades"]
        == 1
    )

    assert (
        report["sell_trades"]
        == 1
    )


def test_equity_analysis():

    generator = (
        BacktestReportGenerator()
    )

    report = (
        generator.generate_equity_analysis(
            create_result(),
        )
    )

    assert (
        report[
            "peak_equity"
        ]
        == 101000
    )


def test_full_report():

    generator = (
        BacktestReportGenerator()
    )

    report = (
        generator.generate_full_report(
            create_result(),
        )
    )

    assert (
        "summary"
        in report
    )

    assert (
        "trades"
        in report
    )

    assert (
        "equity"
        in report
    )


def test_narrative():

    generator = (
        BacktestReportGenerator()
    )

    narrative = (
        generator.narrative(
            create_result(),
        )
    )

    assert (
        "Sharpe ratio"
        in narrative
    )

    assert (
        "trades"
        in narrative
    )
