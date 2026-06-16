import {
    get,
} from "./api";


export interface HealthComponent {
    status: string;

    error?: string;

    latency_ms?: number;

    details?: Record<
        string,
        unknown
    >;
}


export interface HealthResponse {
    status:
        | "healthy"
        | "degraded"
        | "unhealthy";

    components: Record<
        string,
        HealthComponent
    >;

    timestamp?: string;
}


export interface MetricsResponse {
    content: string;
}


export interface VersionResponse {
    application: string;

    version: string;

    environment: string;
}


export async function getHealthStatus(
): Promise<
    HealthResponse
> {

    return get<
        HealthResponse
    >(
        "/health",
    );
}


export async function getMetrics(
): Promise<
    MetricsResponse
> {

    return get<
        MetricsResponse
    >(
        "/metrics",
    );
}


export async function getVersion(
): Promise<
    VersionResponse
> {

    return get<
        VersionResponse
    >(
        "/version",
    );
}
