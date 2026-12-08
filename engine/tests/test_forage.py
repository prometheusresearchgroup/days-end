"""Forage is a decision tree. No instance map. Session cost is resolved work."""

from days_end.session import handle, new_session
from days_end.tunables import FORAGE_AFTERNOON_HOURS


def test_forage_stays_on_tree_and_yields_one_plant_not_a_catalog():
    s = new_session()
    handle(s, {"cmd": "open_hatch"})
    out = handle(s, {"cmd": "start_forage", "approach": "forage"})
    assert out["surface"] == "decision_tree"
    assert out["tree"]["kind"] == "forage"
    assert out["tactical"] is None
    out = handle(s, {"cmd": "resolve_forage"})
    kinds = [i["kind"] for i in out["loadout"]["carried"]]
    assert kinds.count("plant") == 1
    assert "rifle" not in kinds
    assert "explosive" not in kinds
    assert out["tree"]["contact"] is False
    assert out["tactical"] is None


def test_forage_spends_an_afternoon_of_world_time():
    s = new_session()
    hour0 = handle(s, {"cmd": "state"})["world"]["hour"]
    handle(s, {"cmd": "start_forage", "approach": "forage"})
    out = handle(s, {"cmd": "resolve_forage"})
    assert out["world"]["hour"] == hour0 + FORAGE_AFTERNOON_HOURS


def test_forage_tells_are_observation_not_instructions():
    s = new_session()
    out = handle(s, {"cmd": "start_forage", "approach": "forage"})
    tells = out["tree"]["tells"]
    blob = " ".join(tells)
    assert "use light" not in blob.lower()
    assert "hosts_sluggish" in tells or "dark" in tells


def test_store_moves_carried_to_bunker_not_the_corpse():
    s = new_session()
    handle(s, {"cmd": "start_forage", "approach": "forage"})
    handle(s, {"cmd": "resolve_forage"})
    out = handle(s, {"cmd": "store_carried"})
    assert out["loadout"]["carried"] == []
    assert any(i["kind"] == "plant" for i in out["bunker"]["stores"])
