import {
    render,
    screen,
} from "@testing-library/react";

import {
    QueryClient,
    QueryClientProvider,
} from "@tanstack/react-query";

import {
    MemoryRouter,
} from "react-router-dom";

import {
    describe,
    expect,
    it,
    vi,
} from "vitest";

import Dashboard from "@/pages/Dashboard";


vi.mock(
    "@/services/systemService",
    () => ({
        getHealthStatus:
            vi.fn(),
    }),
);


import {
    getHealthStatus,
} from "@/services/systemService";


function renderDashboard() {

    const queryClient =
        new QueryClient({
            defaultOptions: {
                queries: {
                    retry: false,
                },
            },
        });

    return render(
        <QueryClientProvider
            client={queryClient}
        >
            <MemoryRouter>
                <Dashboard />
            </MemoryRouter>
        </QueryClientProvider>,
    );
}


describe(
    "Dashboard",
    () => {

        it(
            "renders dashboard title",
            async () => {

                vi.mocked(
                    getHealthStatus,
                ).mockResolvedValue(
                    {
                        status:
                            "healthy",

                        components:
                            {},
                    },
                );

                renderDashboard();

                expect(
                    screen.getByRole(
                        "heading",
                        {
                            name:
                                "Dashboard",
                        },
                    ),
                ).toBeInTheDocument();
            },
        );

        it(
            "renders navigation links",
            async () => {

                vi.mocked(
                    getHealthStatus,
                ).mockResolvedValue(
                    {
                        status:
                            "healthy",

                        components:
                            {},
                    },
                );

                renderDashboard();

                expect(
                    screen.getByRole(
                        "link",
                        {
                            name:
                                /open/i,
                        },
                    ),
                ).toBeInTheDocument();

                expect(
                    screen.getByText(
                        /Recommendations/i,
                    ),
                ).toBeInTheDocument();

                expect(
                    screen.getByText(
                        /Backtesting/i,
                    ),
                ).toBeInTheDocument();

                expect(
                    screen.getByText(
                        /Execution/i,
                    ),
                ).toBeInTheDocument();

                expect(
                    screen.getByText(
                        /Workflow Traces/i,
                    ),
                ).toBeInTheDocument();
            },
        );

        it(
            "renders health status",
            async () => {

                vi.mocked(
                    getHealthStatus,
                ).mockResolvedValue(
                    {
                        status:
                            "healthy",

                        components:
                            {
                                database:
                                    {
                                        status:
                                            "healthy",
                                    },
                            },
                    },
                );

                renderDashboard();

                expect(
                    await screen.findByText(
                        /Overall Status:/i,
                    ),
                ).toBeInTheDocument();

                expect(
                    screen.getByText(
                        /healthy/i,
                    ),
                ).toBeInTheDocument();

                expect(
                    screen.getByText(
                        /database/i,
                    ),
                ).toBeInTheDocument();
            },
        );

        it(
            "renders error state",
            async () => {

                vi.mocked(
                    getHealthStatus,
                ).mockRejectedValue(
                    new Error(
                        "Request failed",
                    ),
                );

                renderDashboard();

                expect(
                    await screen.findByText(
                        /Unable to retrieve health information/i,
                    ),
                ).toBeInTheDocument();
            },
        );
    },
);
