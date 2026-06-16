import {
    render,
    screen,
    waitFor,
} from "@testing-library/react";

import userEvent from "@testing-library/user-event";

import {
    QueryClient,
    QueryClientProvider,
} from "@tanstack/react-query";

import {
    describe,
    expect,
    it,
    vi,
    beforeEach,
} from "vitest";

import Recommendations from "@/pages/Recommendations";

import {
    generateRecommendation,
} from "@/services/recommendationService";


vi.mock(
    "@/services/recommendationService",
    () => ({
        generateRecommendation:
            vi.fn(),
    }),
);


function renderRecommendations() {

    const queryClient =
        new QueryClient({
            defaultOptions: {
                queries: {
                    retry: false,
                },

                mutations: {
                    retry: false,
                },
            },
        });

    return render(
        <QueryClientProvider
            client={queryClient}
        >
            <Recommendations />
        </QueryClientProvider>,
    );
}


describe(
    "Recommendations",
    () => {

        beforeEach(
            () => {

                vi.clearAllMocks();
            },
        );

        it(
            "renders recommendation form",
            () => {

                renderRecommendations();

                expect(
                    screen.getByRole(
                        "heading",
                        {
                            name:
                                /Recommendations/i,
                        },
                    ),
                ).toBeInTheDocument();

                expect(
                    screen.getByLabelText(
                        /Symbol/i,
                    ),
                ).toBeInTheDocument();

                expect(
                    screen.getByRole(
                        "button",
                        {
                            name:
                                /Generate Recommendation/i,
                        },
                    ),
                ).toBeInTheDocument();
            },
        );

        it(
            "submits recommendation request",
            async () => {

                vi.mocked(
                    generateRecommendation,
                ).mockResolvedValue(
                    {
                        symbol:
                            "AAPL",

                        recommendation:
                            "BUY",

                        confidence:
                            0.92,

                        rationale:
                            "Strong technical momentum.",

                        component_scores:
                            {
                                technical:
                                    0.95,

                                sentiment:
                                    0.88,
                            },
                    },
                );

                renderRecommendations();

                const user =
                    userEvent.setup();

                await user.type(
                    screen.getByLabelText(
                        /Symbol/i,
                    ),
                    "aapl",
                );

                await user.click(
                    screen.getByRole(
                        "button",
                        {
                            name:
                                /Generate Recommendation/i,
                        },
                    ),
                );

                await waitFor(
                    () => {

                        expect(
                            generateRecommendation,
                        ).toHaveBeenCalledWith(
                            {
                                symbol:
                                    "AAPL",
                            },
                        );
                    },
                );
            },
        );

        it(
            "renders recommendation results",
            async () => {

                vi.mocked(
                    generateRecommendation,
                ).mockResolvedValue(
                    {
                        symbol:
                            "MSFT",

                        recommendation:
                            "BUY",

                        confidence:
                            0.85,

                        rationale:
                            "Favorable multi-agent consensus.",

                        component_scores:
                            {
                                technical:
                                    0.90,

                                fundamentals:
                                    0.80,
                            },
                    },
                );

                renderRecommendations();

                const user =
                    userEvent.setup();

                await user.type(
                    screen.getByLabelText(
                        /Symbol/i,
                    ),
                    "MSFT",
                );

                await user.click(
                    screen.getByRole(
                        "button",
                        {
                            name:
                                /Generate Recommendation/i,
                        },
                    ),
                );

                expect(
                    await screen.findByText(
                        "MSFT",
                    ),
                ).toBeInTheDocument();

                expect(
                    screen.getByText(
                        /BUY/i,
                    ),
                ).toBeInTheDocument();

                expect(
                    screen.getByText(
                        /Favorable multi-agent consensus/i,
                    ),
                ).toBeInTheDocument();
            },
        );

        it(
            "renders error state",
            async () => {

                vi.mocked(
                    generateRecommendation,
                ).mockRejectedValue(
                    new Error(
                        "Generation failed",
                    ),
                );

                renderRecommendations();

                const user =
                    userEvent.setup();

                await user.type(
                    screen.getByLabelText(
                        /Symbol/i,
                    ),
                    "AAPL",
                );

                await user.click(
                    screen.getByRole(
                        "button",
                        {
                            name:
                                /Generate Recommendation/i,
                        },
                    ),
                );

                expect(
                    await screen.findByText(
                        /Unable to generate recommendation/i,
                    ),
                ).toBeInTheDocument();
            },
        );

        it(
            "normalizes input symbols",
            async () => {

                vi.mocked(
                    generateRecommendation,
                ).mockResolvedValue(
                    {
                        symbol:
                            "TSLA",

                        recommendation:
                            "HOLD",

                        confidence:
                            0.60,

                        rationale:
                            "Neutral outlook.",

                        component_scores:
                            {},
                    },
                );

                renderRecommendations();

                const user =
                    userEvent.setup();

                await user.type(
                    screen.getByLabelText(
                        /Symbol/i,
                    ),
                    " tsla ",
                );

                await user.click(
                    screen.getByRole(
                        "button",
                        {
                            name:
                                /Generate Recommendation/i,
                        },
                    ),
                );

                await waitFor(
                    () => {

                        expect(
                            generateRecommendation,
                        ).toHaveBeenCalledWith(
                            {
                                symbol:
                                    "TSLA",
                            },
                        );
                    },
                );
            },
        );
    },
);
