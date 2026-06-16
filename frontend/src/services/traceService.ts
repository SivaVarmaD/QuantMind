import {
    get,
} from "./api";


export interface TraceSummary {
    workflow_id: string;

    request_id: string;

    symbol: string;

    created_at: string;
}


export interface TraceRecord {
    agent: string;

    status:
        | "PENDING"
        | "RUNNING"
        | "COMPLETED"
        | "FAILED";

    started_at?: string;

    completed_at?: string;

    metadata?: Record<
        string,
        unknown
    >;
}


export interface TraceDetail {
    workflow_id: string;

    request_id: string;

    symbol: string;

    created_at: string;

    metadata?: Record<
        string,
        unknown
    >;

    records: TraceRecord[];
}


export async function listTraces(
): Promise<
    TraceSummary[]
> {

    return get<
        TraceSummary[]
    >(
        "/traces",
    );
}


export async function getTrace(
    workflowId: string,
): Promise<
    TraceDetail
> {

    return get<
        TraceDetail
    >(
        `/traces/${workflowId}`,
    );
}


export async function listTracesBySymbol(
    symbol: string,
): Promise<
    TraceSummary[]
> {

    return get<
        TraceSummary[]
    >(
        "/traces",
        {
            symbol:
                symbol
                    .trim()
                    .toUpperCase(),
        },
    );
}


export async function listTracesByRequest(
    requestId: string,
): Promise<
    TraceSummary[]
> {

    return get<
        TraceSummary[]
    >(
        "/traces",
        {
            request_id:
                requestId,
        },
    );
}
