from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import select

from quantmind.storage.postgres import (
    Base,
    PostgreSQLManager,
)


class TestEntity(Base):

    __tablename__ = (
        "test_entities"
    )

    id = Column(
        Integer,
        primary_key=True,
    )

    name = Column(
        String(100),
        nullable=False,
    )


def create_manager():

    manager = PostgreSQLManager(
        database_url=(
            "sqlite+pysqlite:///:memory:"
        ),
    )

    manager.create_tables()

    return manager


def test_session_commit():

    manager = create_manager()

    with manager.session() as session:

        session.add(
            TestEntity(
                name="quantmind",
            )
        )

    with manager.session() as session:

        result = session.execute(
            select(
                TestEntity,
            )
        )

        entity = (
            result.scalars()
            .first()
        )

        assert (
            entity.name
            == "quantmind"
        )


def test_health_check():

    manager = create_manager()

    health = (
        manager.health_check()
    )

    assert (
        health["status"]
        == "healthy"
    )


def test_dispose():

    manager = create_manager()

    manager.dispose()

    assert True
