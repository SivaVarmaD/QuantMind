from __future__ import annotations

from quantmind.agents.fundamental.metrics import (
    debt_to_equity,
    earnings_growth,
    free_cash_flow_margin,
    pe_ratio,
    profit_margin,
    return_on_equity,
    revenue_growth,
)

from quantmind.agents.fundamental.scoring import (
    percentage_score,
)

from quantmind.agents.fundamental.schemas import (
    FinancialSnapshot,
    FundamentalMetric,
    FundamentalRecommendation,
)

from quantmind.domain.agent_outputs import (
    FundamentalOutput,
)


class FundamentalAnalysisAgent:

    name = "fundamental_analysis"

    def analyze(
        self,
        snapshot: FinancialSnapshot,
    ) -> FundamentalRecommendation:

        metrics = []

        revenue = revenue_growth(
            snapshot.revenue_current,
            snapshot.revenue_previous,
        )

        earnings = earnings_growth(
            snapshot.net_income_current,
            snapshot.net_income_previous,
        )

        margin = profit_margin(
            snapshot.operating_income,
            snapshot.revenue_current,
        )

        fcf_margin = (
            free_cash_flow_margin(
                snapshot.free_cash_flow,
                snapshot.revenue_current,
            )
        )

        dte = debt_to_equity(
            snapshot.total_debt,
            snapshot.shareholders_equity,
        )

        roe = return_on_equity(
            snapshot.net_income_current,
            snapshot.shareholders_equity,
        )

        pe = pe_ratio(
            snapshot.share_price,
            snapshot.earnings_per_share,
        )

        metric_data = [
            (
                "Revenue Growth",
                revenue,
                percentage_score(
                    revenue,
                    15,
                    0,
                ),
            ),
            (
                "Earnings Growth",
                earnings,
                percentage_score(
                    earnings,
                    15,
                    0,
                ),
            ),
            (
                "Profit Margin",
                margin,
                percentage_score(
                    margin,
                    20,
                    5,
                ),
            ),
            (
                "FCF Margin",
                fcf_margin,
                percentage_score(
                    fcf_margin,
                    15,
                    0,
                ),
            ),
            (
                "Debt-to-Equity",
                dte,
                percentage_score(
                    dte,
                    0.5,
                    2.0,
                    inverse=True,
                ),
            ),
            (
                "ROE",
                roe,
                percentage_score(
                    roe,
                    15,
                    5,
                ),
            ),
            (
                "P/E Ratio",
                pe,
                percentage_score(
                    pe,
                    15,
                    35,
                    inverse=True,
                ),
            ),
        ]

        for (
            name,
            value,
            score,
        ) in metric_data:

            metrics.append(
                FundamentalMetric(
                    name=name,
                    value=round(
                        value,
                        2,
                    ),
                    score=score,
                    explanation=(
                        f"{name}: "
                        f"{value:.2f}"
                    ),
                )
            )

        final_score = int(
            sum(
                metric.score
                for metric in metrics
            )
            / len(metrics)
        )

        explanation = (
            f"Fundamental score "
            f"{final_score}/100 "
            f"derived from "
            f"{len(metrics)} "
            f"financial metrics."
        )

        return (
            FundamentalRecommendation(
                score=final_score,
                explanation=explanation,
                metrics=metrics,
            )
        )

    def generate_output(
        self,
        snapshot: FinancialSnapshot,
    ) -> FundamentalOutput:

        recommendation = (
            self.analyze(
                snapshot,
            )
        )

        return FundamentalOutput(
            score=recommendation.score,
            explanation=(
                recommendation.explanation
            ),
        )

    def health_check(
        self,
    ) -> dict:

        return {
            "agent": self.name,
            "status": "healthy",
        }
