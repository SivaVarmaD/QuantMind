import {
    useState,
} from "react";

import {
    useQuery,
} from "@tanstack/react-query";

import {
    getTrace,
    listTraces,
} from "@/services/traceService";


interface TraceSummary {
    workflow_id: string;

    created_at?: string;

    symbol?: string;
}


interface TraceRecord {
    agent: string;

    status: string;

    started_at?: string;

    completed_at?: string;

    metadata?: Record<
        string,
        unknown
    >;
}


interface TraceDetail {
    workflow_id: string;

    metadata?: Record<
        string,
        unknown
    >;

    records?: TraceRecord[];
}


export default function Traces() {

    const [
        selectedWorkflow,
        setSelectedWorkflow,
    ] = useState<
        string | null
    >(
        null,
    );

    const tracesQuery =
        useQuery({
            queryKey: [
                "traces",
            ],

            queryFn:
                listTraces,

            refetchInterval:
                30_000,
        });

    const traceDetailQuery =
        useQuery({
            queryKey: [
                "trace",
                selectedWorkflow,
            ],

            queryFn: () =>
                getTrace(
                    selectedWorkflow!,
                ),

            enabled:
                selectedWorkflow !==
                null,
        });

    const workflows =
        tracesQuery.data as
            | TraceSummary[]
            | undefined;

    const trace =
        traceDetailQuery.data as
            | TraceDetail
            | undefined;

    return (
        <div className="traces-page">

            <section className="page-header">

                <h1>
                    Workflow Traces
                </h1>

                <p>
                    Explore orchestrator
                    executions and inspect
                    agent-level activity.
                </p>

            </section>

            <div className="traces-layout">

                <section className="trace-list-card">

                    <h2>
                        Recent Workflows
                    </h2>

                    {tracesQuery
                        .isLoading && (

                        <p>
                            Loading
                            workflows...
                        </p>

                    )}

                    {tracesQuery
                        .isError && (

                        <p>
                            Failed to load
                            workflows.
                        </p>

                    )}

                    <div className="trace-list">

                        {workflows?.map(
                            (
                                workflow,
                            ) => (

                                <button
                                    key={
                                        workflow
                                            .workflow_id
                                    }
                                    className={
                                        selectedWorkflow ===
                                        workflow
                                            .workflow_id
                                            ? "trace-item active"
                                            : "trace-item"
                                    }
                                    onClick={() =>
                                        setSelectedWorkflow(
                                            workflow
                                                .workflow_id,
                                        )
                                    }
                                >

                                    <div>

                                        <strong>

                                            {
                                                workflow
                                                    .workflow_id
                                            }

                                        </strong>

                                    </div>

                                    {workflow.symbol && (

                                        <div>

                                            Symbol:
                                            {" "}
                                            {
                                                workflow
                                                    .symbol
                                            }

                                        </div>

                                    )}

                                    {workflow.created_at && (

                                        <div>

                                            {
                                                workflow
                                                    .created_at
                                            }

                                        </div>

                                    )}

                                </button>

                            ),
                        )}

                    </div>

                </section>

                <section className="trace-detail-card">

                    <h2>
                        Trace Details
                    </h2>

                    {!selectedWorkflow && (

                        <p>
                            Select a
                            workflow to
                            inspect its
                            execution
                            history.
                        </p>

                    )}

                    {traceDetailQuery
                        .isLoading && (

                        <p>
                            Loading trace
                            details...
                        </p>

                    )}

                    {traceDetailQuery
                        .isError && (

                        <p>
                            Failed to load
                            trace details.
                        </p>

                    )}

                    {trace && (

                        <div className="trace-content">

                            <div className="trace-metadata">

                                <h3>
                                    Workflow
                                </h3>

                                <p>

                                    {
                                        trace
                                            .workflow_id
                                    }

                                </p>

                            </div>

                            {trace.metadata && (

                                <div>

                                    <h3>
                                        Metadata
                                    </h3>

                                    <pre>

                                        {JSON.stringify(
                                            trace.metadata,
                                            null,
                                            2,
                                        )}

                                    </pre>

                                </div>

                            )}

                            {trace.records && (

                                <div>

                                    <h3>
                                        Agent
                                        Execution
                                    </h3>

                                    <table>

                                        <thead>

                                            <tr>

                                                <th>
                                                    Agent
                                                </th>

                                                <th>
                                                    Status
                                                </th>

                                                <th>
                                                    Started
                                                </th>

                                                <th>
                                                    Completed
                                                </th>

                                            </tr>

                                        </thead>

                                        <tbody>

                                            {trace.records.map(
                                                (
                                                    record,
                                                    index,
                                                ) => (

                                                    <tr
                                                        key={`${record.agent}-${index}`}
                                                    >

                                                        <td>

                                                            {
                                                                record.agent
                                                            }

                                                        </td>

                                                        <td>

                                                            {
                                                                record.status
                                                            }

                                                        </td>

                                                        <td>

                                                            {record.started_at ??
                                                                "-"}

                                                        </td>

                                                        <td>

                                                            {record.completed_at ??
                                                                "-"}

                                                        </td>

                                                    </tr>

                                                ),
                                            )}

                                        </tbody>

                                    </table>

                                </div>

                            )}

                        </div>

                    )}

                </section>

            </div>

        </div>
    );
}
