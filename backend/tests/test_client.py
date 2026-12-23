from pathlib import Path

import pytest
from garmin_personal_api import (
    DEFAULT_BEARER_TOKEN_CACHE_FILE,
    BearerToken,
    PersonalApiAuthenticator,
)

import garmin_client


def test_token_cache_uses_tmp_on_vercel(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("VERCEL", "1")
    assert garmin_client.token_cache_file().name == "garmin-bearer-token.json"
    monkeypatch.delenv("VERCEL")
    assert garmin_client.token_cache_file() == Path(DEFAULT_BEARER_TOKEN_CACHE_FILE)


def test_connect_exchanges_env_key_for_bearer_token(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    seen: list[str] = []

    def fake_obtain(self: object, api_key: str, **_: object) -> BearerToken:
        seen.append(api_key)
        return BearerToken(access_token="tok", expires_at=0)

    monkeypatch.setenv("GARMIN_PERSONAL_API_KEY", "test-key")
    monkeypatch.setattr(garmin_client, "token_cache_file", lambda: tmp_path / "t.json")
    monkeypatch.setattr(PersonalApiAuthenticator, "obtain_token", fake_obtain)

    with garmin_client.connect() as client:
        assert isinstance(client, garmin_client.GarminPersonalApiClient)
    assert seen == ["test-key"]


def test_connect_fails_without_key(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.delenv("GARMIN_PERSONAL_API_KEY", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path))  # hide any real key file
    monkeypatch.setattr(garmin_client, "token_cache_file", lambda: tmp_path / "t.json")
    with pytest.raises(garmin_client.GarminPersonalApiError):
        garmin_client.connect()
