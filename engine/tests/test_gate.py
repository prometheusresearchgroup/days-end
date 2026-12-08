"""Auth gate is a separate module from the game book."""

from days_end.gate import check_token


def test_missing_token_denies():
    ok, reason = check_token(provided=None, expected="secret-test")
    assert ok is False
    assert reason == "missing"


def test_wrong_token_denies():
    ok, reason = check_token(provided="nope", expected="secret-test")
    assert ok is False
    assert reason == "mismatch"


def test_right_token_allows_without_copying_secret_into_game():
    ok, reason = check_token(provided="secret-test", expected="secret-test")
    assert ok is True
    assert reason == "ok"
