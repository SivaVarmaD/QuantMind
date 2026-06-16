import {
    useMemo,
} from "react";

import {
    useLocation,
} from "react-router-dom";

import {
    useAppDispatch,
    useAppSelector,
} from "@/store/hooks";

import {
    logout,
    selectCurrentUser,
} from "@/store/authSlice";


interface PageMetadata {
    title: string;

    description: string;
}


const PAGE_METADATA:
    Record<
        string,
        PageMetadata
    > = {
        "/dashboard": {
            title:
                "Dashboard",

            description:
                "Overview of the QuantMind platform.",
        },

        "/recommendations": {
            title:
                "Recommendations",

            description:
                "Generate and review investment decisions.",
        },

        "/backtesting": {
            title:
                "Backtesting",

            description:
                "Evaluate strategies using historical data.",
        },

        "/execution": {
            title:
                "Execution",

            description:
                "Simulate trades and monitor portfolios.",
        },

        "/traces": {
            title:
                "Workflow Traces",

            description:
                "Inspect orchestrator execution details.",
        },
    };


export function Header() {

    const location =
        useLocation();

    const dispatch =
        useAppDispatch();

    const currentUser =
        useAppSelector(
            selectCurrentUser,
        );

    const metadata =
        useMemo(
            () =>
                PAGE_METADATA[
                    location.pathname
                ] ?? {
                    title:
                        "QuantMind",

                    description:
                        "Investment intelligence platform.",
                },
            [
                location.pathname,
            ],
        );

    const handleLogout =
        () => {

            dispatch(
                logout(),
            );
        };

    return (
        <header className="app-header">

            <div className="header-content">

                <div className="header-context">

                    <h1>

                        {
                            metadata.title
                        }

                    </h1>

                    <p>

                        {
                            metadata
                                .description
                        }

                    </p>

                </div>

                <div className="header-actions">

                    <div className="user-info">

                        <span className="user-name">

                            {currentUser
                                ?.name ??
                                "Guest"}

                        </span>

                        <span className="user-role">

                            {currentUser
                                ?.role ??
                                "Viewer"}

                        </span>

                    </div>

                    <button
                        type="button"
                        className="logout-button"
                        onClick={
                            handleLogout
                        }
                    >

                        Sign Out

                    </button>

                </div>

            </div>

        </header>
    );
}
