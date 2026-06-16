import React from "react";
import ReactDOM from "react-dom/client";

import {
    QueryClient,
    QueryClientProvider,
} from "@tanstack/react-query";

import {
    BrowserRouter,
} from "react-router-dom";

import {
    Provider,
} from "react-redux";

import App from "./App";

import {
    store,
} from "@/store";

import "./styles/global.css";


const queryClient =
    new QueryClient({
        defaultOptions: {
            queries: {
                retry: 1,

                staleTime:
                    60_000,

                refetchOnWindowFocus:
                    false,
            },

            mutations: {
                retry: 0,
            },
        },
    });


ReactDOM.createRoot(
    document.getElementById(
        "root",
    ) as HTMLElement,
).render(
    <React.StrictMode>
        <Provider
            store={store}
        >
            <QueryClientProvider
                client={
                    queryClient
                }
            >
                <BrowserRouter>
                    <App />
                </BrowserRouter>
            </QueryClientProvider>
        </Provider>
    </React.StrictMode>,
);
