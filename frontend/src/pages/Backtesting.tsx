import {
    useState,
} from "react";

import {
    useMutation,
} from "@tanstack/react-query";

import {
    LineChart,
    Line,
    CartesianGrid,
    XAxis,
    YAxis,
    Tooltip,
    ResponsiveContainer,
} from "recharts";

import {
    runBacktest,
} from "@/services/backtestingService";


interface BacktestMetrics {
    sharpe_ratio: number;

    sortino_ratio: number;

    maximum_drawdown: number;

    win_rate: number;

    cagr: number;

    volatility: number;
}


interface EquityPoint {
    timestamp: string;

    equity: number;
}


interface BacktestResponse {
    symbol: string;

    total_return: number;

    trades: number;

    metrics: BacktestMetrics;

    report: {
        equity_curve?: EquityPoint[];
    };
}


export default function Backtesting() {

    const [
        symbol,
        setSymbol,
    ] = useState(
        "",
    );

    const mutation =
        useMutation({
            mutationFn:
                runBacktest,
        });

    const handleSubmit = (
        event: React.FormEvent,
    ) => {

        event.preventDefault();

        if (
            symbol.trim()
            .length === 0
        ) {

            return;
        }

        mutation.mutate(
            {
                symbol:
                    symbol
                    .trim()
                    .toUpperCase(),
            },
        );
    };

    const result =
        mutation.data as
            | BacktestResponse
            | undefined;

    return (
        <div className="backtesting-page">

            <section className="page-header">

                <h1>
                    Backtesting
                </h1>

                <p>
                    Evaluate strategies
                    against historical
                    market conditions.
                </p>

            </section>

            <section className="backtest-form-card">

                <form
                    onSubmit={
                        handleSubmit
                    }
                >

                    <label htmlFor="symbol">

                        Symbol

                    </label>

                    <input
                        id="symbol"
                        type="text"
                        placeholder="AAPL"
                        value={symbol}
                        onChange={(
                            event,
                        ) =>
                            setSymbol(
                                event
                                .target
                                .value,
                            )
                        }
                    />

                    <button
                        type="submit"
                        disabled={
                            mutation.isPending
                        }
                    >

                        {mutation.isPending
                            ? "Running..."
                            : "Run Backtest"}

                    </button>

                </form>

            </section>

            {mutation.isError && (

                <div className="error-card">

                    Failed to run
                    backtest.

                </div>

            )}

            {result && (

                <section className="backtest-results">

                    <div className="metrics-grid">

                        <div className="metric-card">

                            <h3>
                                Total Return
                            </h3>

                            <p>

                                {(
                                    result.total_return *
                                    100
                                ).toFixed(
                                    2,
                                )}

                                %

                            </p>

                        </div>

                        <div className="metric-card">

                            <h3>
                                Sharpe Ratio
                            </h3>

                            <p>

                                {
                                    result
                                    .metrics
                                    .sharpe_ratio
                                }

                            </p>

                        </div>

                        <div className="metric-card">

                            <h3>
                                Win Rate
                            </h3>

                            <p>

                                {(
                                    result
                                    .metrics
                                    .win_rate *
                                    100
                                ).toFixed(
                                    1,
                                )}

                                %

                            </p>

                        </div>

                        <div className="metric-card">

                            <h3>
                                Trades
                            </h3>

                            <p>

                                {
                                    result
                                    .trades
                                }

                            </p>

                        </div>

                    </div>

                    {result.report
                        ?.equity_curve && (

                        <div className="chart-card">

                            <h2>
                                Equity Curve
                            </h2>

                            <ResponsiveContainer
                                width="100%"
                                height={350}
                            >

                                <LineChart
                                    data={
                                        result
                                        .report
                                        .equity_curve
                                    }
                                >

                                    <CartesianGrid />

                                    <XAxis
                                        dataKey={
                                            "timestamp"
                                        }
                                    />

                                    <YAxis />

                                    <Tooltip />

                                    <Line
                                        type="monotone"
                                        dataKey={
                                            "equity"
                                        }
                                    />

                                </LineChart>

                            </ResponsiveContainer>

                        </div>

                    )}

                </section>

            )}

        </div>
    );
}
