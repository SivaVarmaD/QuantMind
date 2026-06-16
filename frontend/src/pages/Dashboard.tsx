import {
    Link,
} from "react-router-dom";

import {
    useQuery,
} from "@tanstack/react-query";

import {
    getHealthStatus,
} from "@/services/systemService";


export default function Dashboard() {

    const {
        data,
        isLoading,
        isError,
    } = useQuery({
        queryKey: [
            "system-health",
        ],
        queryFn:
            getHealthStatus,
        refetchInterval:
            30_000,
    });

    return (
        <div className="dashboard-page">

            <section className="dashboard-header">

                <div>
                    <h1>
                        Dashboard
                    </h1>

                    <p>
                        Overview of the
                        QuantMind platform.
                    </p>
                </div>

            </section>

            <section className="dashboard-grid">

                <div className="dashboard-card">

                    <h2>
                        Recommendations
                    </h2>

                    <p>
                        Generate and review
                        investment decisions
                        produced by the
                        multi-agent system.
                    </p>

                    <Link
                        to="/recommendations"
                    >
                        Open
                    </Link>

                </div>

                <div className="dashboard-card">

                    <h2>
                        Backtesting
                    </h2>

                    <p>
                        Evaluate strategies
                        against historical
                        market data.
                    </p>

                    <Link
                        to="/backtesting"
                    >
                        Open
                    </Link>

                </div>

                <div className="dashboard-card">

                    <h2>
                        Execution
                    </h2>

                    <p>
                        Simulate order
                        execution and monitor
                        portfolio activity.
                    </p>

                    <Link
                        to="/execution"
                    >
                        Open
                    </Link>

                </div>

                <div className="dashboard-card">

                    <h2>
                        Workflow Traces
                    </h2>

                    <p>
                        Inspect orchestrator
                        execution history and
                        agent behavior.
                    </p>

                    <Link
                        to="/traces"
                    >
                        Open
                    </Link>

                </div>

            </section>

            <section className="dashboard-status">

                <h2>
                    System Status
                </h2>

                {isLoading && (
                    <p>
                        Loading health
                        information...
                    </p>
                )}

                {isError && (
                    <p>
                        Unable to retrieve
                        health information.
                    </p>
                )}

                {data && (
                    <div className="status-card">

                        <p>
                            Overall Status:
                            {" "}
                            <strong>
                                {data.status}
                            </strong>
                        </p>

                        {data.components && (
                            <ul>

                                {Object.entries(
                                    data.components,
                                ).map(
                                    (
                                        [
                                            name,
                                            component,
                                        ],
                                    ) => (
                                        <li
                                            key={
                                                name
                                            }
                                        >
                                            {name}
                                            :
                                            {" "}
                                            {
                                                (
                                                    component as {
                                                        status: string;
                                                    }
                                                )
                                                    .status
                                            }
                                        </li>
                                    ),
                                )}

                            </ul>
                        )}

                    </div>
                )}

            </section>

        </div>
    );
}
