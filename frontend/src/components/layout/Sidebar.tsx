import {
    NavLink,
} from "react-router-dom";


interface NavigationItem {
    label: string;

    path: string;

    description: string;
}


const navigationItems:
    NavigationItem[] = [
        {
            label:
                "Dashboard",

            path:
                "/dashboard",

            description:
                "Platform overview",
        },

        {
            label:
                "Recommendations",

            path:
                "/recommendations",

            description:
                "Investment decisions",
        },

        {
            label:
                "Backtesting",

            path:
                "/backtesting",

            description:
                "Strategy evaluation",
        },

        {
            label:
                "Execution",

            path:
                "/execution",

            description:
                "Order simulation",
        },

        {
            label:
                "Traces",

            path:
                "/traces",

            description:
                "Workflow inspection",
        },
    ];


export function Sidebar() {

    return (
        <aside className="sidebar">

            <div className="sidebar-header">

                <h2>
                    QuantMind
                </h2>

                <p>
                    Multi-Agent
                    Investment
                    Intelligence
                </p>

            </div>

            <nav
                className="sidebar-nav"
            >

                <ul>

                    {navigationItems.map(
                        (
                            item,
                        ) => (

                            <li
                                key={
                                    item.path
                                }
                            >

                                <NavLink
                                    to={
                                        item.path
                                    }
                                    className={(
                                        {
                                            isActive,
                                        },
                                    ) =>
                                        isActive
                                            ? "sidebar-link active"
                                            : "sidebar-link"
                                    }
                                >

                                    <div className="sidebar-link-content">

                                        <span className="sidebar-link-title">

                                            {
                                                item.label
                                            }

                                        </span>

                                        <span className="sidebar-link-description">

                                            {
                                                item.description
                                            }

                                        </span>

                                    </div>

                                </NavLink>

                            </li>

                        ),
                    )}

                </ul>

            </nav>

            <div className="sidebar-footer">

                <small>

                    QuantMind
                    v1.0.0

                </small>

            </div>

        </aside>
    );
}
