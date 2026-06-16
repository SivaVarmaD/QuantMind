from pydantic import SecretStr

from quantmind.config.environments import (
    apply_environment_profile,
    get_environment_profile,
)

from quantmind.config.secrets import (
    SecretManager,
    SecretNotFoundError,
    load_application_secrets,
)

from quantmind.config.settings import (
    Settings,
    get_settings,
    reset_settings_cache,
)


def test_default_settings():

    settings = Settings()

    assert (
        settings.app_name
        == "QuantMind"
    )

    assert (
        settings.api_port
        == 8000
    )


def test_environment_profile():

    settings = Settings(
        environment="testing",
    )

    updated = (
        apply_environment_profile(
            settings,
        )
    )

    assert (
        updated.log_level
        == "WARNING"
    )

    assert (
        updated.metrics_enabled
        is False
    )


def test_secret_manager():

    manager = SecretManager(
        {
            "API_KEY":
            "secret",
        }
    )

    value = manager.get(
        "API_KEY",
    )

    assert (
        value
        == "secret"
    )


def test_missing_secret():

    manager = SecretManager(
        {},
    )

    try:

        manager.get(
            "MISSING",
            required=True,
        )

        assert False

    except SecretNotFoundError:

        assert True


def test_secret_str():

    manager = SecretManager(
        {
            "TOKEN":
            "abc123",
        }
    )

    secret = (
        manager.get_secret(
            "TOKEN",
        )
    )

    assert isinstance(
        secret,
        SecretStr,
    )

    assert (
        secret
        .get_secret_value()
        == "abc123"
    )


def test_settings_cache():

    first = get_settings()

    second = get_settings()

    assert first is second

    reset_settings_cache()

    third = get_settings()

    assert third is not first


def test_load_application_secrets():

    settings = Settings(
        jwt_secret_key=(
            SecretStr(
                "jwt-secret",
            )
        ),
    )

    secrets = (
        load_application_secrets(
            settings,
        )
    )

    assert (
        secrets[
            "jwt_secret_key"
        ]
        .get_secret_value()
        == "jwt-secret"
    )
