"""Hideout tick and sky: 1 real day = 1 world day. Larder is real-time."""

from days_end.session import handle, new_session


def test_sky_is_one_to_one_not_twenty_five():
    s = new_session()
    out = handle(s, {"cmd": "tick", "real_hours": 24})
    assert out["world"]["day"] == 2
    assert out["world"]["ratio"] == 1
    assert "25" not in str(out["world"])


def test_idle_schematic_does_not_vacuum_pantry():
    s = new_session()
    before = handle(s, {"cmd": "state"})["bunker"]["larder"]
    handle(s, {"cmd": "tick", "real_hours": 0.25, "presence": True})
    after = handle(s, {"cmd": "state"})["bunker"]["larder"]
    assert after == before


def test_provisioned_week_offline_is_almost_flat():
    s = new_session()
    start = handle(s, {"cmd": "state"})["bunker"]["larder"]
    out = handle(s, {"cmd": "tick", "real_hours": 24 * 7})
    larder = out["bunker"]["larder"]
    for key in ("water", "calories", "wood"):
        assert larder[key] >= start[key] * 0.9
    assert out["bunker"]["ruin"] is False


def test_thin_larder_ruins_at_month_and_keeps_name_and_scores():
    s = new_session()
    handle(s, {"cmd": "set_larder", "water": 0.5, "calories": 0.5, "wood": 0.5})
    handle(s, {"cmd": "set_scores", "trust": 12, "bad_actor": 3})
    out = handle(s, {"cmd": "tick", "real_hours": 24 * 30})
    assert out["bunker"]["ruin"] is True
    assert out["bunker"]["name"] == "Hole-1"
    assert out["bunker"]["scores"]["trust"] == 12
    assert out["bunker"]["scores"]["bad_actor"] == 3


def test_fat_larder_small_crew_survives_month():
    s = new_session()
    handle(s, {"cmd": "set_larder", "water": 400, "calories": 400, "wood": 400})
    out = handle(s, {"cmd": "tick", "real_hours": 24 * 30})
    assert out["bunker"]["ruin"] is False
