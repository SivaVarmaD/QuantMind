from __future__ import annotations

import pandas as pd

from quantmind.domain.agent_outputs import (
    RiskOutput,
)

from quantmind.domain.enums import (
    RiskLevel,
)

from quantmind.risk_management.controls import (
    drawdown,
    drawdown_control,
    maximum_exposure_check,
    recommend_stop_loss,
    volatility_adjusted_allocation,
)

from quantmind.risk_management.diversification import (
    evaluate_diversification,
)

from quantmind.risk_management.position_sizing import (
    fixed_fractional_position_size,
)

from quantmind.risk_management.schemas import (
    RiskInput,
    RiskRecommendation,
)

from quantmind.risk_management.var import (
    historical_var,
)


class RiskManagementAgent:
    """
    Institutional-style risk management agent.

    Responsibilities:
    - Position sizing
    - Exposure checks
    - Volatility-adjusted allocations
    - Diversification analysis
    - Value-at-Risk estimation
    - Drawdown monitoring
    """

    name = "risk_management"

    def analyze(
        self,
        risk_input: RiskInput,
        returns: pd.Series,
        portfolio_history: list[float] | None = None,
        portfolio_weights: list[float] | None = None,
        sectors: list[str] | None = None,
    ) -> RiskRecommendation:

        position_size = (
            fixed_fractional_position_size(
                portfolio_value=(
                    risk_input.portfolio_value
                ),
                asset_price=(
                    risk_input.asset_price
                ),
                stop_loss_pct=(
                    risk_input.stop_loss_pct
                ),
                risk_pct=(
                    risk_input.max_portfolio_risk_pct
                ),
            )
        )

        var_result = historical_var(
            returns=returns,
            confidence_level=0.95,
            portfolio_value=(
                risk_input.portfolio_value
            ),
        )

        allocation = (
            volatility_adjusted_allocation(
                annualized_volatility=(
                    risk_input.annualized_volatility
                ),
            )
        )

        exposure_ok = (
            maximum_exposure_check(
                current_exposure_pct=(
                    risk_input.current_exposure_pct
                ),
                proposed_allocation_pct=(
                    allocation
                ),
            )
        )

        diversification_score = None

        if portfolio_weights:

            diversification = (
                evaluate_diversification(
                    weights=portfolio_weights,
                    sectors=sectors,
                )
            )

            diversification_score = (
                diversification
                .diversification_score
            )

        current_drawdown = 0.0

        drawdown_ok = True

        if portfolio_history:

            current_drawdown = (
                drawdown(
                    portfolio_history
                )
            )

            drawdown_ok = (
                drawdown_control(
                    portfolio_history
                )
            )

        risk_points = 0

        if (
            risk_input
            .annualized_volatility
            > 0.35
        ):
            risk_points += 1

        if (
            var_result.value_at_risk
            > (
                risk_input.portfolio_value
                * 0.03
            )
        ):
            risk_points += 1

        if not exposure_ok:
            risk_points += 1

        if not drawdown_ok:
            risk_points += 1

        if (
            diversification_score
            is not None
            and diversification_score
            < 50
        ):
            risk_points += 1

        if risk_points <= 1:

            risk_level = (
                RiskLevel.LOW
            )

        elif risk_points <= 3:

            risk_level = (
                RiskLevel.MEDIUM
            )

        else:

            risk_level = (
                RiskLevel.HIGH
            )

        stop_loss = (
            recommend_stop_loss(
                entry_price=(
                    risk_input.asset_price
                ),
                stop_loss_pct=(
                    risk_input.stop_loss_pct
                ),
            )
        )

        explanation = (
            f"Risk level classified as "
            f"{risk_level.value}. "
            f"VaR={var_result.value_at_risk:.2f}, "
            f"allocation={allocation:.2%}, "
            f"exposure_ok={exposure_ok}, "
            f"drawdown={current_drawdown:.2%}, "
            f"stop_loss={stop_loss:.2f}."
        )

        return RiskRecommendation(
            risk_level=risk_level,
            allocation_suggestion=round(
                allocation,
                4,
            ),
            explanation=explanation,
            position_size=position_size,
            var=var_result,
        )

    def generate_output(
        self,
        risk_input: RiskInput,
        returns: pd.Series,
        portfolio_history: list[float] | None = None,
        portfolio_weights: list[float] | None = None,
        sectors: list[str] | None = None,
    ) -> RiskOutput:

        recommendation = (
            self.analyze(
                risk_input=risk_input,
                returns=returns,
                portfolio_history=(
                    portfolio_history
                ),
                portfolio_weights=(
                    portfolio_weights
                ),
                sectors=sectors,
            )
        )

        return RiskOutput(
            risk_level=(
                recommendation
                .risk_level
            ),
            allocation_suggestion=(
                recommendation
                .allocation_suggestion
            ),
            explanation=(
                recommendation
                .explanation
            ),
        )

    def health_check(
        self,
    ) -> dict:

        return {
            "agent": self.name,
            "status": "healthy",
        }
