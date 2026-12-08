"""One Gen 1 host. Observe. Head-kill. Body hits are not death."""

from days_end.session import handle, new_session


def test_body_hit_does_not_kill_host():
    s = new_session()
    handle(s, {"cmd": "tactical_act", "act": "sneak"})
    out = handle(s, {"cmd": "tactical_act", "act": "body_hit"})
    assert out["tactical"]["host"]["alive"] is True
    assert out["tactical"]["host"]["wounded"] is True


def test_crush_head_from_behind_kills_host_and_player_lives():
    s = new_session()
    handle(s, {"cmd": "tactical_act", "act": "sneak"})
    out = handle(s, {"cmd": "tactical_act", "act": "crush_head"})
    assert out["tactical"]["host"]["alive"] is False
    assert out["tactical"]["host"]["head"] is False
    assert out["loadout"]["alive"] is True
    assert out["bunker"]["id"] == "bunker-1"


def test_same_light_same_glow():
    s = new_session()
    a = handle(s, {"cmd": "tactical_act", "act": "shine_light"})
    s2 = new_session()
    b = handle(s2, {"cmd": "tactical_act", "act": "shine_light"})
    assert a["tactical"]["host"]["glow"] is True
    assert a["tactical"]["host"]["glow"] == b["tactical"]["host"]["glow"]
    assert a["tactical"]["host"]["glow_minutes"] == b["tactical"]["host"]["glow_minutes"]


def test_day_host_is_sluggish_without_a_tutorial_flag():
    s = new_session()
    out = handle(s, {"cmd": "tactical_act", "act": "sneak"})
    assert out["world"]["is_day"] is True
    assert out["tactical"]["host"]["sluggish"] is True
    assert out["tactical"]["host"]["gen"] == 1
    assert out["tactical"]["host"]["fed_on"] == "starch_sugar"


def test_detected_front_crush_kills_the_loadout_not_the_hole():
    s = new_session()
    handle(s, {"cmd": "set_scores", "trust": 7, "bad_actor": 2})
    handle(s, {"cmd": "store_carried"})
    handle(s, {"cmd": "start_forage", "approach": "forage"})
    handle(s, {"cmd": "resolve_forage"})
    # Plant is carried; club was stored.
    out = handle(s, {"cmd": "tactical_act", "act": "crush_head"})
    assert out["corpse"]["loot"]
    assert any(i["kind"] == "plant" for i in out["corpse"]["loot"])
    assert out["bunker"]["id"] == "bunker-1"
    assert out["bunker"]["scores"]["trust"] == 7
    assert out["bunker"]["scores"]["bad_actor"] == 2
    assert any(i["kind"] == "club" for i in out["bunker"]["stores"])
    assert out["loadout"]["face_id"] != "face-1"
    assert out["loadout"]["alive"] is True
    assert out["npc_ties"] == []
    assert out["corpse"]["nft_burn"] == "dormant"
