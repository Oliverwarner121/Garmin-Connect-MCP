"""Typed client for the Garmin Connect Personal API."""

import os
import tempfile
from pathlib import Path

from garmin_personal_api import (
    DEFAULT_BEARER_TOKEN_CACHE_FILE,
    GarminPersonalApiClient,
    GarminPersonalApiError,
    HttpError,
    PersonalApiAuthenticator,
    resolve_api_key,
)

__all__ = ["GarminPersonalApiClient", "GarminPersonalApiError", "HttpError", "connect"]


def token_cache_file() -> Path:
    # Vercel functions can only write to the temp dir; the library's cache can't be disabled.
    if os.environ.get("VERCEL"):
        return Path(tempfile.gettempdir()) / "garmin-bearer-token.json"
    return Path(DEFAULT_BEARER_TOKEN_CACHE_FILE)


def connect() -> GarminPersonalApiClient:
    """Return a client authenticated with GARMIN_PERSONAL_API_KEY. Caller closes it."""
    with PersonalApiAuthenticator(bearer_token_cache_file=token_cache_file()) as auth:
        token = auth.obtain_token(resolve_api_key())
    return GarminPersonalApiClient(token.access_token)
