import pytest

from fastapi import HTTPException

from quantmind.api.auth import (
    JWTManager,
    UserRole,
)


def test_token_creation():

    manager = JWTManager(
        secret_key="test",
    )

    token = (
        manager
        .create_access_token(
            username="alice",
            role=(
                UserRole.ANALYST
            ),
        )
    )

    assert isinstance(
        token,
        str,
    )


def test_token_decoding():

    manager = JWTManager(
        secret_key="test",
    )

    token = (
        manager
        .create_access_token(
            username="alice",
            role=(
                UserRole.ADMIN
            ),
        )
    )

    user = (
        manager
        .decode_token(
            token,
        )
    )

    assert (
        user.username
        == "alice"
    )

    assert (
        user.role
        == UserRole.ADMIN
    )


def test_invalid_token():

    manager = JWTManager(
        secret_key="test",
    )

    with pytest.raises(
        HTTPException,
    ):

        manager.decode_token(
            "invalid",
        )
