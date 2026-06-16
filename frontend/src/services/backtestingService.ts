import {
    get,
    post,
} from "./api";


export interface BacktestRequest {
    symbol: string;

    strategy_name?: string;

    start_date?: string;

    end_date?: string;

    initial_capital?: number;
}


export interface BacktestMetrics {
    sharpe_ratio: number;

    sortino_ratio: number;

    maximum_drawdown: number;

    win_rate: number;

    cagr: number;

    volatility: number;
}


export interface EquityCurvePoint {
    timestamp: string;

    equity: number;
}


export interface BacktestResponse {
    id?: number;

    symbol: string;

    strategy_name: string;

    total_return: number;

    trades: number;

    metrics: BacktestMetrics;

    report: {
        equity_curve?: EquityCurvePoint[];

        trade_log?: Array<{
            symbol: string;

            side: "BUY" | "SELL";

            quantity: number;

            price: number;

            timestamp: string;
        }>;
    };

    created_at?: string;
}


export interface BacktestHistoryItem {
    id: number;

    symbol: string;

    strategy_name: string;

    total_return: number;

    created_at: string;
}


export async function runBacktest(
    request: BacktestRequest,
): Promise<
    BacktestResponse
> {

    return post<
        BacktestRequest,
        BacktestResponse
    >(
        "/backtests",
        {
            symbol:
                request.symbol
                    .trim()
                    .toUpperCase(),

            strategy_name:
                request.strategy_name ??
                "quantmind_default",

            start_date:
                request.start_date,

            end_date:
                request.end_date,

            initial_capital:
                request.initial_capital ??
                100_000,
        },
    );
}


export async function getBacktestHistory(
    symbol?: string,
): Promise<
    BacktestHistoryItem[]
> {

    const params =
        symbol
            ? {
                  symbol:
                      symbol
                          .trim()
                          .toUpperCase(),
              }
            : undefined;

    return get<
        BacktestHistoryItem[]
    >(
        "/backtests",
        params,
    );
}


export async function getBacktest(
    id: number,
): Promise<
    BacktestResponse
> {

    return get<
        BacktestResponse
    >(
        `/backtests/${id}`,
    );
}
