"""QuantMind configuration package.

This package supersedes the original ``quantmind.config`` module. It also
re-exports a module-level ``settings`` instance so existing imports of the
form ``from quantmind.config import settings`` continue to work.
"""

from quantmind.config.settings import (
    Settings,
    get_settings,
    reset_settings_cache,
)

# Backwards-compatible module-level settings instance.
settings = get_settings()

__all__ = [
    "Settings",
    "get_settings",
    "reset_settings_cache",
    "settings",
]
