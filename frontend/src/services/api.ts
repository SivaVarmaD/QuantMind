import axios, {
    AxiosError,
    AxiosInstance,
    InternalAxiosRequestConfig,
} from "axios";

import {
    store,
} from "@/store";

import {
    logout,
} from "@/store/authSlice";


const API_BASE_URL =
    import.meta.env
        .VITE_API_URL ??
    "/api";


export interface ApiError {
    message: string;

    status?: number;

    details?: unknown;
}


export const apiClient:
    AxiosInstance =
        axios.create({
            baseURL:
                API_BASE_URL,

            timeout:
                30_000,

            headers: {
                "Content-Type":
                    "application/json",
            },
        });


apiClient.interceptors.request.use(
    (
        config:
            InternalAxiosRequestConfig,
    ) => {

        const token =
            store
                .getState()
                .auth
                .accessToken;

        if (
            token
        ) {

            config.headers.Authorization =
                `Bearer ${token}`;
        }

        return config;
    },
);


apiClient.interceptors.response.use(
    (
        response,
    ) => response,

    (
        error:
            AxiosError,
    ) => {

        if (
            error.response
                ?.status ===
            401
        ) {

            store.dispatch(
                logout(),
            );
        }

        return Promise.reject(
            normalizeError(
                error,
            ),
        );
    },
);


function normalizeError(
    error: AxiosError,
): ApiError {

    return {
        message:
            (
                error.response
                    ?.data as {
                    detail?: string;
                }
            )?.detail ??
            error.message ??
            "Unexpected error",

        status:
            error.response
                ?.status,

        details:
            error.response
                ?.data,
    };
}


export async function get<
    TResponse,
>(
    url: string,
    params?: Record<
        string,
        unknown
    >,
): Promise<TResponse> {

    const response =
        await apiClient.get<
            TResponse
        >(
            url,
            {
                params,
            },
        );

    return response.data;
}


export async function post<
    TRequest,
    TResponse,
>(
    url: string,
    payload: TRequest,
): Promise<TResponse> {

    const response =
        await apiClient.post<
            TResponse
        >(
            url,
            payload,
        );

    return response.data;
}


export async function put<
    TRequest,
    TResponse,
>(
    url: string,
    payload: TRequest,
): Promise<TResponse> {

    const response =
        await apiClient.put<
            TResponse
        >(
            url,
            payload,
        );

    return response.data;
}


export async function remove<
    TResponse,
>(
    url: string,
): Promise<TResponse> {

    const response =
        await apiClient.delete<
            TResponse
        >(
            url,
        );

    return response.data;
}
