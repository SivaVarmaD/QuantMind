from __future__ import annotations

from contextlib import contextmanager
from typing import Any
from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker


Base = declarative_base()


class PostgreSQLManager:
    """
    PostgreSQL connection manager used by
    QuantMind repositories.

    Responsibilities:
    - Engine creation
    - Session lifecycle management
    - Health checks
    - Schema initialization
    """

    def __init__(
        self,
        database_url: str,
        echo: bool = False,
        pool_size: int = 10,
        max_overflow: int = 20,
    ) -> None:

        self.database_url = (
            database_url
        )

        self.engine: Engine = (
            create_engine(
                database_url,
                echo=echo,
                pool_pre_ping=True,
                pool_size=pool_size,
                max_overflow=max_overflow,
                future=True,
            )
        )

        self._session_factory = (
            sessionmaker(
                bind=self.engine,
                autoflush=False,
                autocommit=False,
                expire_on_commit=False,
                class_=Session,
            )
        )

    @contextmanager
    def session(
        self,
    ) -> Generator[
        Session,
        None,
        None,
    ]:
        """
        Provide transactional session.
        """

        session = (
            self._session_factory()
        )

        try:

            yield session

            session.commit()

        except Exception:

            session.rollback()

            raise

        finally:

            session.close()

    def create_tables(
        self,
    ) -> None:
        """
        Create all registered tables.
        """

        Base.metadata.create_all(
            bind=self.engine,
        )

    def drop_tables(
        self,
    ) -> None:
        """
        Drop all registered tables.
        """

        Base.metadata.drop_all(
            bind=self.engine,
        )

    def health_check(
        self,
    ) -> dict[str, Any]:
        """
        Verify database connectivity.
        """

        try:

            with self.engine.connect() as conn:

                conn.exec_driver_sql(
                    "SELECT 1",
                )

            return {
                "status": "healthy",
                "backend": "postgresql",
            }

        except Exception as exc:

            return {
                "status": "unhealthy",
                "backend": "postgresql",
                "error": str(exc),
            }

    def dispose(
        self,
    ) -> None:
        """
        Dispose engine resources.
        """

        self.engine.dispose()
