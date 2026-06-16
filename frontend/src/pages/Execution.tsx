import {
    useState,
} from "react";

import {
    useMutation,
    useQuery,
    useQueryClient,
} from "@tanstack/react-query";

import {
    getAccountSummary,
    submitOrder,
} from "@/services/executionService";


interface AccountSummary {
    cash: number;

    market_value: number;

    equity: number;

    positions: number;

    executions: number;
}


export default function Execution() {

    const queryClient =
        useQueryClient();

    const [
        symbol,
        setSymbol,
    ] = useState(
        "",
    );

    const [
        quantity,
        setQuantity,
    ] = useState(
        100,
    );

    const [
        side,
        setSide,
    ] = useState<
        "BUY" | "SELL"
    >(
        "BUY",
    );

    const {
        data,
        isLoading,
        isError,
    } = useQuery({
        queryKey: [
            "account-summary",
        ],
        queryFn:
            getAccountSummary,
        refetchInterval:
            15_000,
    });

    const orderMutation =
        useMutation({
            mutationFn:
                submitOrder,

            onSuccess: () => {

                queryClient
                    .invalidateQueries(
                        {
                            queryKey: [
                                "account-summary",
                            ],
                        },
                    );
            },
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

        orderMutation.mutate(
            {
                symbol:
                    symbol
                    .trim()
                    .toUpperCase(),

                side,

                order_type:
                    "MARKET",

                quantity,
            },
        );
    };

    const account =
        data as
            | AccountSummary
            | undefined;

    return (
        <div className="execution-page">

            <section className="page-header">

                <h1>
                    Execution Simulator
                </h1>

                <p>
                    Submit simulated
                    orders and monitor
                    portfolio state.
                </p>

            </section>

            <section className="execution-layout">

                <div className="execution-card">

                    <h2>
                        Submit Order
                    </h2>

                    <form
                        onSubmit={
                            handleSubmit
                        }
                    >

                        <label
                            htmlFor="symbol"
                        >

                            Symbol

                        </label>

                        <input
                            id="symbol"
                            type="text"
                            value={symbol}
                            placeholder="AAPL"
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

                        <label
                            htmlFor="side"
                        >

                            Side

                        </label>

                        <select
                            id="side"
                            value={side}
                            onChange={(
                                event,
                            ) =>
                                setSide(
                                    event
                                    .target
                                    .value as
                                        | "BUY"
                                        | "SELL",
                                )
                            }
                        >

                            <option value="BUY">

                                BUY

                            </option>

                            <option value="SELL">

                                SELL

                            </option>

                        </select>

                        <label
                            htmlFor="quantity"
                        >

                            Quantity

                        </label>

                        <input
                            id="quantity"
                            type="number"
                            min={1}
                            value={
                                quantity
                            }
                            onChange={(
                                event,
                            ) =>
                                setQuantity(
                                    Number(
                                        event
                                        .target
                                        .value,
                                    ),
                                )
                            }
                        />

                        <button
                            type="submit"
                            disabled={
                                orderMutation
                                    .isPending
                            }
                        >

                            {orderMutation
                                .isPending
                                ? "Submitting..."
                                : "Submit Order"}

                        </button>

                    </form>

                    {orderMutation
                        .isSuccess && (

                        <div className="success-card">

                            Order submitted
                            successfully.

                        </div>

                    )}

                    {orderMutation
                        .isError && (

                        <div className="error-card">

                            Failed to submit
                            order.

                        </div>

                    )}

                </div>

                <div className="execution-card">

                    <h2>
                        Portfolio Summary
                    </h2>

                    {isLoading && (

                        <p>
                            Loading
                            portfolio...
                        </p>

                    )}

                    {isError && (

                        <p>
                            Unable to load
                            portfolio.
                        </p>

                    )}

                    {account && (

                        <div className="portfolio-grid">

                            <div className="metric-card">

                                <h3>
                                    Cash
                                </h3>

                                <p>

                                    $
                                    {account
                                        .cash
                                        .toLocaleString()}

                                </p>

                            </div>

                            <div className="metric-card">

                                <h3>
                                    Market Value
                                </h3>

                                <p>

                                    $
                                    {account
                                        .market_value
                                        .toLocaleString()}

                                </p>

                            </div>

                            <div className="metric-card">

                                <h3>
                                    Equity
                                </h3>

                                <p>

                                    $
                                    {account
                                        .equity
                                        .toLocaleString()}

                                </p>

                            </div>

                            <div className="metric-card">

                                <h3>
                                    Positions
                                </h3>

                                <p>

                                    {
                                        account
                                        .positions
                                    }

                                </p>

                            </div>

                            <div className="metric-card">

                                <h3>
                                    Executions
                                </h3>

                                <p>

                                    {
                                        account
                                        .executions
                                    }

                                </p>

                            </div>

                        </div>

                    )}

                </div>

            </section>

        </div>
    );
}
