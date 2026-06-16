import {
    Navigate,
    Route,
    Routes,
} from "react-router-dom";

import Dashboard from "@/pages/Dashboard";
import Recommendations from "@/pages/Recommendations";
import Backtesting from "@/pages/Backtesting";
import Execution from "@/pages/Execution";
import Traces from "@/pages/Traces";

import {
    useAppSelector,
} from "@/store/hooks";

import {
    selectIsAuthenticated,
} from "@/store/authSlice";

import {
    Sidebar,
} from "@/components/layout/Sidebar";

import {
    Header,
} from "@/components/layout/Header";


interface ProtectedRouteProps {
    children: JSX.Element;
}


function ProtectedRoute(
    {
        children,
    }: ProtectedRouteProps,
) {

    const isAuthenticated =
        useAppSelector(
            selectIsAuthenticated,
        );

    if (
        !isAuthenticated
    ) {

        return (
            <Navigate
                to="/"
                replace
            />
        );
    }

    return children;
}


function LandingPage() {

    return (
        <div className="landing-page">
            <div className="landing-content">
                <h1>
                    QuantMind
                </h1>

                <p>
                    Multi-agent
                    investment
                    intelligence
                    platform.
                </p>
            </div>
        </div>
    );
}


function ApplicationLayout() {

    return (
        <div className="app-layout">

            <Sidebar />

            <div className="app-content">

                <Header />

                <main className="page-container">

                    <Routes>

                        <Route
                            path="/dashboard"
                            element={
                                <Dashboard />
                            }
                        />

                        <Route
                            path="/recommendations"
                            element={
                                <Recommendations />
                            }
                        />

                        <Route
                            path="/backtesting"
                            element={
                                <Backtesting />
                            }
                        />

                        <Route
                            path="/execution"
                            element={
                                <Execution />
                            }
                        />

                        <Route
                            path="/traces"
                            element={
                                <Traces />
                            }
                        />

                        <Route
                            path="*"
                            element={
                                <Navigate
                                    to="/dashboard"
                                    replace
                                />
                            }
                        />

                    </Routes>

                </main>

            </div>

        </div>
    );
}


export default function App() {

    return (
        <Routes>

            <Route
                path="/"
                element={
                    <LandingPage />
                }
            />

            <Route
                path="/*"
                element={
                    <ProtectedRoute>

                        <ApplicationLayout />

                    </ProtectedRoute>
                }
            />

        </Routes>
    );
}
