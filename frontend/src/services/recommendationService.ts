import {
    get,
    post,
} from "./api";


export type RecommendationType =
    | "BUY"
    | "HOLD"
    | "SELL";


export interface RecommendationRequest {
    symbol: string;
}


export interface RecommendationResponse {
    symbol: string;

    recommendation:
        RecommendationType;

    confidence: number;

    rationale: string;

    component_scores:
        Record<
            string,
            number
        >;

    created_at?: string;
}


export interface RecommendationHistoryItem {
    id: number;

    symbol: string;

    recommendation:
        RecommendationType;

    confidence: number;

    created_at: string;
}


export async function generateRecommendation(
    request: RecommendationRequest,
): Promise<
    RecommendationResponse
> {

    return post<
        RecommendationRequest,
        RecommendationResponse
    >(
        "/recommendations",
        {
            symbol:
                request.symbol
                    .trim()
                    .toUpperCase(),
        },
    );
}


export async function getRecommendationHistory(
    symbol?: string,
): Promise<
    RecommendationHistoryItem[]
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
        RecommendationHistoryItem[]
    >(
        "/recommendations",
        params,
    );
}


export async function getLatestRecommendation(
    symbol: string,
): Promise<
    RecommendationResponse
> {

    return get<
        RecommendationResponse
    >(
        `/recommendations/${symbol
            .trim()
            .toUpperCase()}`,
    );
}
