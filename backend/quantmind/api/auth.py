from __future__ import annotations

from datetime import datetime
from datetime import timedelta
from enum import Enum

import jwt

from fastapi import Depends
from fastapi import HTTPException
from fastapi import Security
from fastapi import status

from fastapi.security import (
    HTTPAuthorizationCredentials,
    HTTPBearer,
)

from pydantic import BaseModel


class UserRole(
    str,
    Enum,
):
    ADMIN = "admin"

    ANALYST = "analyst"

    VIEWER = "viewer"


class TokenPayload(
    BaseModel,
):
    sub: str

    role: UserRole

    exp: int


class AuthenticatedUser(
    BaseModel,
):
    username: str

    role: UserRole


class JWTManager:
    """
    JWT authentication manager for
    QuantMind APIs.
    """

    def __init__(
        self,
        secret_key: str,
        algorithm: str = "HS256",
        access_token_minutes: int = 60,
    ) -> None:

        self.secret_key = (
            secret_key
        )

        self.algorithm = (
            algorithm
        )

        self.access_token_minutes = (
            access_token_minutes
        )

    def create_access_token(
        self,
        username: str,
        role: UserRole,
    ) -> str:

        expires_at = (
            datetime.utcnow()
            + timedelta(
                minutes=(
                    self
                    .access_token_minutes
                )
            )
        )

        payload = {
            "sub": username,
            "role": role.value,
            "exp": int(
                expires_at.timestamp()
            ),
        }

        return jwt.encode(
            payload,
            self.secret_key,
            algorithm=(
                self.algorithm
            ),
        )

    def decode_token(
        self,
        token: str,
    ) -> AuthenticatedUser:

        try:

            payload = jwt.decode(
                token,
                self.secret_key,
                algorithms=[
                    self.algorithm
                ],
            )

            validated = (
                TokenPayload(
                    **payload,
                )
            )

            return (
                AuthenticatedUser(
                    username=(
                        validated.sub
                    ),
                    role=(
                        validated.role
                    ),
                )
            )

        except jwt.ExpiredSignatureError:

            raise HTTPException(
                status_code=(
                    status
                    .HTTP_401_UNAUTHORIZED
                ),
                detail=(
                    "Token expired."
                ),
            )

        except Exception:

            raise HTTPException(
                status_code=(
                    status
                    .HTTP_401_UNAUTHORIZED
                ),
                detail=(
                    "Invalid token."
                ),
            )


security = HTTPBearer()


def get_jwt_manager(
) -> JWTManager:
    """
    Replace this with settings-based
    dependency injection in production.
    """

    return JWTManager(
        secret_key=(
            "quantmind-dev-secret"
        ),
    )


def get_current_user(
    credentials:
    HTTPAuthorizationCredentials = (
        Security(
            security,
        )
    ),
    manager: JWTManager = (
        Depends(
            get_jwt_manager,
        )
    ),
) -> AuthenticatedUser:

    return manager.decode_token(
        credentials.credentials,
    )


def require_roles(
    allowed_roles:
    list[UserRole],
):

    def dependency(
        current_user:
        AuthenticatedUser = (
            Depends(
                get_current_user,
            )
        ),
    ) -> AuthenticatedUser:

        if (
            current_user.role
            not in allowed_roles
        ):

            raise HTTPException(
                status_code=(
                    status
                    .HTTP_403_FORBIDDEN
                ),
                detail=(
                    "Insufficient "
                    "permissions."
                ),
            )

        return current_user

    return dependency
