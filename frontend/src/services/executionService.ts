import {
    get,
    post,
} from "./api";


export type OrderSide =
    | "BUY"
    | "SELL";


export type OrderType =
    | "MARKET"
    | "LIMIT";


export interface SubmitOrderRequest {
    symbol: string;

    side: OrderSide;

    order_type: OrderType;

    quantity: number;

    limit_price?: number;
}


export interface ExecutionResponse {
    execution_id: string;

    symbol: string;

    side: OrderSide;

    quantity: number;

    executed_price: number;

    executed_at: string;

    status:
        | "FILLED"
        | "REJECTED"
        | "PENDING";
}


export interface AccountSummary {
    cash: number;

    market_value: number;

    equity: number;

    positions: number;

    executions: number;
}


export interface PortfolioPosition {
    symbol: string;

    quantity: number;

    average_price: number;

    market_price: number;

    market_value: number;

    unrealized_pnl: number;
}


export interface PortfolioResponse {
    portfolio_id: string;

    cash: number;

    market_value: number;

    equity: number;

    positions: PortfolioPosition[];

    updated_at?: string;
}


export interface ExecutionHistoryItem {
    execution_id: string;

    symbol: string;

    side: OrderSide;

    quantity: number;

    executed_price: number;

    executed_at: string;

    status: string;
}


export async function submitOrder(
    request: SubmitOrderRequest,
): Promise<
    ExecutionResponse
> {

    return post<
        SubmitOrderRequest,
        ExecutionResponse
    >(
        "/execution/orders",
        {
            symbol:
                request.symbol
                    .trim()
                    .toUpperCase(),

            side:
                request.side,

            order_type:
                request.order_type,

            quantity:
                request.quantity,

            limit_price:
                request.limit_price,
        },
    );
}


export async function getAccountSummary(
): Promise<
    AccountSummary
> {

    return get<
        AccountSummary
    >(
        "/execution/summary",
    );
}


export async function getPortfolio(
): Promise<
    PortfolioResponse
> {

    return get<
        PortfolioResponse
    >(
        "/execution/portfolio",
    );
}


export async function getExecutionHistory(
): Promise<
    ExecutionHistoryItem[]
> {

    return get<
        ExecutionHistoryItem[]
    >(
        "/execution/history",
    );
}


export async function getExecution(
    executionId: string,
): Promise<
    ExecutionResponse
> {

    return get<
        ExecutionResponse
    >(
        `/execution/history/${executionId}`,
    );
}
