"""Initial QuantMind schema.

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-06-15
"""

from alembic import op
import sqlalchemy as sa


revision = "0001_initial_schema"

down_revision = None

branch_labels = None

depends_on = None


def upgrade() -> None:

    op.create_table(
        "recommendations",
        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
        ),
        sa.Column(
            "symbol",
            sa.String(32),
            nullable=False,
        ),
        sa.Column(
            "recommendation",
            sa.String(16),
            nullable=False,
        ),
        sa.Column(
            "confidence",
            sa.Float(),
            nullable=False,
        ),
        sa.Column(
            "rationale",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "component_scores",
            sa.JSON(),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
        ),
    )

    op.create_index(
        "ix_recommendations_symbol",
        "recommendations",
        ["symbol"],
    )

    op.create_table(
        "backtests",
        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
        ),
        sa.Column(
            "symbol",
            sa.String(32),
            nullable=False,
        ),
        sa.Column(
            "strategy_name",
            sa.String(128),
            nullable=False,
        ),
        sa.Column(
            "total_return",
            sa.Float(),
            nullable=False,
        ),
        sa.Column(
            "report",
            sa.JSON(),
            nullable=False,
        ),
    )

    op.create_table(
        "portfolio_snapshots",
        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
        ),
        sa.Column(
            "portfolio_id",
            sa.String(64),
            nullable=False,
        ),
        sa.Column(
            "cash",
            sa.Float(),
            nullable=False,
        ),
        sa.Column(
            "total_market_value",
            sa.Float(),
            nullable=False,
        ),
        sa.Column(
            "total_equity",
            sa.Float(),
            nullable=False,
        ),
        sa.Column(
            "holdings",
            sa.JSON(),
            nullable=False,
        ),
    )

    op.create_table(
        "execution_traces",
        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
        ),
        sa.Column(
            "workflow_id",
            sa.String(128),
            nullable=False,
            unique=True,
        ),
        sa.Column(
            "request_id",
            sa.String(128),
            nullable=False,
        ),
        sa.Column(
            "symbol",
            sa.String(32),
            nullable=False,
        ),
        sa.Column(
            "trace_data",
            sa.JSON(),
            nullable=False,
        ),
        sa.Column(
            "metadata",
            sa.JSON(),
            nullable=False,
        ),
    )


def downgrade() -> None:

    op.drop_table(
        "execution_traces",
    )

    op.drop_table(
        "portfolio_snapshots",
    )

    op.drop_table(
        "backtests",
    )

    op.drop_index(
        "ix_recommendations_symbol",
        table_name=(
            "recommendations"
        ),
    )

    op.drop_table(
        "recommendations",
    )
