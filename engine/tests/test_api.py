"""JSON command surface for any mobile graphic client."""

import json

from days_end.session import SURFACES, handle, new_session


def test_state_is_json_serializable_and_names_four_surfaces():
    s = new_session()
    raw = json.dumps(handle(s, {"cmd": "state"}))
    data = json.loads(raw)
    assert data["schema"] == "days-end.phase1.v1"
    assert data["surface"] in SURFACES
    assert set(SURFACES) == {
        "bunker_schematic",
        "city_board",
        "decision_tree",
        "tactical_board",
    }
    assert "email" not in raw
    assert "wallet" not in raw
    assert "token" not in raw


def test_unknown_command_fails_closed():
    s = new_session()
    try:
        handle(s, {"cmd": "buy_power"})
    except ValueError as err:
        assert "unknown cmd" in str(err)
    else:
        raise AssertionError("pay-to-win style cmd must fail")


def test_no_identity_fields_on_the_book():
    s = new_session()
    out = handle(s, {"cmd": "state"})
    assert "account" not in out
    assert "email" not in out
    assert "telegram" not in out
    bunker = out["bunker"]
    assert bunker["id"].startswith("bunker-")
