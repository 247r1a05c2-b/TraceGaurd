import pytest

from app.security import hash_password, verify_password


def test_password_hash_is_salted_and_verifiable():
    first = hash_password("a-strong-test-password")
    second = hash_password("a-strong-test-password")
    assert first != second
    assert verify_password("a-strong-test-password", first)
    assert not verify_password("wrong-password", first)


def test_password_policy_rejects_short_passwords():
    with pytest.raises(ValueError):
        hash_password("short")


def test_production_secret_is_required(monkeypatch):
    from app.security import _load_signing_secret

    import app.security as security
    monkeypatch.setattr(security, "IS_PRODUCTION", True)
    monkeypatch.delenv("TRACEGAURD_SECRET", raising=False)
    with pytest.raises(RuntimeError, match="TRACEGAURD_SECRET"):
        _load_signing_secret()


def test_production_secret_must_be_long_enough(monkeypatch):
    from app.security import _load_signing_secret

    import app.security as security
    monkeypatch.setattr(security, "IS_PRODUCTION", True)
    monkeypatch.setenv("TRACEGAURD_SECRET", "too-short")
    with pytest.raises(RuntimeError, match="32 characters"):
        _load_signing_secret()
