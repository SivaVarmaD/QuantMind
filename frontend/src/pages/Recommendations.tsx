import {
    useState,
} from "react";

import {
    useMutation,
} from "@tanstack/react-query";

import {
    generateRecommendation,
} from "@/services/recommendationService";


interface RecommendationResponse {
    symbol: string;

    recommendation: string;

    confidence: number;

    rationale: string;

    component_scores: Record<
        string,
        number
    >;
}


export default function Recommendations() {

    const [
        symbol,
        setSymbol,
    ] = useState(
        "",
    );

    const mutation =
        useMutation({
            mutationFn:
                generateRecommendation,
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
            | RecommendationResponse
            | undefined;

    return (
        <div className="recommendations-page">

            <section className="page-header">

                <h1>
                    Recommendations
                </h1>

                <p>
                    Generate investment
                    recommendations using
                    QuantMind's multi-agent
                    decision engine.
                </p>

            </section>

            <section className="recommendation-form-card">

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
                            ? "Generating..."
                            : "Generate Recommendation"}

                    </button>

                </form>

            </section>

            {mutation.isError && (

                <section className="error-card">

                    <p>
                        Unable to generate
                        recommendation.
                        Please try again.
                    </p>

                </section>

            )}

            {result && (

                <section className="recommendation-result">

                    <div className="result-card">

                        <h2>
                            {
                                result.symbol
                            }
                        </h2>

                        <p>

                            Recommendation:

                            {" "}

                            <strong>

                                {
                                    result.recommendation
                                }

                            </strong>

                        </p>

                        <p>

                            Confidence:

                            {" "}

                            <strong>

                                {(
                                    result.confidence *
                                    100
                                ).toFixed(
                                    1,
                                )}

                                %

                            </strong>

                        </p>

                    </div>

                    <div className="result-card">

                        <h3>
                            Rationale
                        </h3>

                        <p>
                            {
                                result.rationale
                            }
                        </p>

                    </div>

                    <div className="result-card">

                        <h3>
                            Component Scores
                        </h3>

                        <table>

                            <thead>

                                <tr>

                                    <th>
                                        Component
                                    </th>

                                    <th>
                                        Score
                                    </th>

                                </tr>

                            </thead>

                            <tbody>

                                {Object.entries(
                                    result.component_scores,
                                ).map(
                                    (
                                        [
                                            component,
                                            score,
                                        ],
                                    ) => (

                                        <tr
                                            key={
                                                component
                                            }
                                        >

                                            <td>
                                                {
                                                    component
                                                }
                                            </td>

                                            <td>

                                                {(
                                                    score *
                                                    100
                                                ).toFixed(
                                                    1,
                                                )}

                                                %

                                            </td>

                                        </tr>

                                    ),
                                )}

                            </tbody>

                        </table>

                    </div>

                </section>

            )}

        </div>
    );
}
