"""Compare console tokens. Never import this from the game book."""

import hmac


def check_token(provided: str | None, expected: str | None) -> tuple[bool, str]:
    """Fail closed. Does not log or return the secret."""
    if not expected:
        return False, "unset"
    if provided is None or provided == "":
        return False, "missing"
    if hmac.compare_digest(str(provided), str(expected)):
        return True, "ok"
    return False, "mismatch"
