"""Days End Phase 1 loop: JSON commands, no graphic toolkit, no identity store."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

from days_end import tunables as T

SURFACES = (
    "bunker_schematic",
    "city_board",
    "decision_tree",
    "tactical_board",
)

APPROACHES = ("silent", "forage", "tactical")


def new_session() -> dict[str, Any]:
    """Opaque bunker book. No account, email, or token."""
    return {
        "schema": "days-end.phase1.v1",
        "surface": "bunker_schematic",
        "world": {
            "day": 1,
            "hour": 8.0,
            "is_day": True,
            "ratio": 1,
            "real_hours_total": 0.0,
        },
        "bunker": {
            "id": "bunker-1",
            "name": T.DEFAULT_BUNKER_NAME,
            "ruin": False,
            "occupants": 1,
            "larder": {
                "water": T.DEFAULT_PILE,
                "calories": T.DEFAULT_PILE,
                "wood": T.DEFAULT_PILE,
                "hygiene": 1.0,
            },
            "stores": [],
            "scores": {
                "trust": 0.0,
                "activity": 0.0,
                "contribution": 0.0,
                "bad_actor": 0.0,
            },
        },
        "loadout": {
            "face_id": "face-1",
            "alive": True,
            "hatch_open": False,
            "carried": [{"id": "club-1", "kind": "club", "qty": 1}],
            "meters": {
                "fatigue": 0.0,
                "hunger": 0.0,
                "hydration": 0.0,
                "sleep_debt": 0.0,
            },
        },
        "tree": None,
        "tactical": None,
        "corpse": None,
        "npc_ties": [],
    }


def handle(session: dict[str, Any], cmd: dict[str, Any]) -> dict[str, Any]:
    """Apply one JSON command. Mutates session. Returns JSON-safe state."""
    if not isinstance(cmd, dict) or "cmd" not in cmd:
        raise ValueError("command must be a JSON object with cmd")
    name = cmd["cmd"]
    if name == "state":
        return snapshot(session)
    if name == "tick":
        _tick(session, cmd)
        return snapshot(session)
    if name == "set_larder":
        for k in ("water", "calories", "wood"):
            if k in cmd:
                session["bunker"]["larder"][k] = float(cmd[k])
        return snapshot(session)
    if name == "set_scores":
        for k in ("trust", "activity", "contribution", "bad_actor"):
            if k in cmd:
                session["bunker"]["scores"][k] = float(cmd[k])
        return snapshot(session)
    if name == "open_hatch":
        session["loadout"]["hatch_open"] = True
        session["surface"] = "city_board"
        return snapshot(session)
    if name == "close_hatch":
        _close_hatch(session)
        return snapshot(session)
    if name == "store_carried":
        _store_carried(session)
        return snapshot(session)
    if name == "start_forage":
        _start_forage(session, cmd)
        return snapshot(session)
    if name == "resolve_forage":
        _resolve_forage(session)
        return snapshot(session)
    if name == "tactical_act":
        _tactical_act(session, cmd)
        return snapshot(session)
    raise ValueError(f"unknown cmd {name!r}")


def snapshot(session: dict[str, Any]) -> dict[str, Any]:
    """Client-facing copy. No identity fields."""
    return deepcopy(session)


def _close_hatch(session: dict[str, Any]) -> None:
    session["loadout"]["hatch_open"] = False
    session["surface"] = "bunker_schematic"
    session["tree"] = None
    session["tactical"] = None
    # Loadout meters pay down at home from pile + berth (canon_time_meters).
    if session["loadout"]["alive"]:
        session["loadout"]["meters"] = {
            "fatigue": 0.0,
            "hunger": 0.0,
            "hydration": 0.0,
            "sleep_debt": 0.0,
        }


def _store_carried(session: dict[str, Any]) -> None:
    carried = session["loadout"]["carried"]
    session["bunker"]["stores"].extend(carried)
    session["loadout"]["carried"] = []


def _tick(session: dict[str, Any], cmd: dict[str, Any]) -> None:
    hours = float(cmd.get("real_hours", 0))
    if hours < 0:
        raise ValueError("real_hours must be >= 0")
    presence = bool(cmd.get("presence", False))
    _advance_sky(session, hours)
    if presence:
        return
    if hours <= 0:
        return
    _drain_larder(session, hours)
    _maybe_ruin(session)


def _advance_sky(session: dict[str, Any], real_hours: float) -> None:
    # Sky 1:1 — real hours are world hours. 25:1 is not used here.
    w = session["world"]
    w["real_hours_total"] += real_hours
    w["hour"] += real_hours
    while w["hour"] >= 24.0:
        w["hour"] -= 24.0
        w["day"] += 1
    # Daylight: 06:00–18:00 world clock.
    w["is_day"] = 6.0 <= w["hour"] < 18.0
    w["ratio"] = 1
    if session["tactical"] and session["tactical"].get("host"):
        session["tactical"]["host"]["sluggish"] = bool(w["is_day"])


def _drain_larder(session: dict[str, Any], real_hours: float) -> None:
    b = session["bunker"]
    if b["ruin"]:
        return
    occ = max(1, int(b["occupants"]))
    larder = b["larder"]
    supply = _min_supply_days(larder, occ)
    days = real_hours / 24.0
    already = session["world"]["real_hours_total"] - real_hours
    drained = 0.0
    step = 0.0
    # Bounded daily steps so mercy / compound switch at canon windows.
    remaining = days
    cursor = already / 24.0
    while remaining > 0:
        chunk = min(1.0, remaining)
        factor = 1.0
        if cursor < T.PROVISIONED_DAYS and supply >= T.PROVISIONED_DAYS:
            factor = T.MERCY_DRAIN
        elif cursor >= T.COMPOUND_AFTER_DAYS:
            factor += T.COMPOUND_EXTRA
        drained += chunk * factor
        cursor += chunk
        remaining -= chunk
        step += 1
        if step > 400:
            raise RuntimeError("larder tick exceeded bound")
    use = drained * T.UNITS_PER_PERSON_REAL_DAY * occ
    for k in ("water", "calories", "wood"):
        larder[k] = max(0.0, larder[k] - use)
    if session["world"]["real_hours_total"] / 24.0 >= T.COMPOUND_AFTER_DAYS:
        larder["hygiene"] = max(0.0, larder["hygiene"] - 0.05 * days)


def _min_supply_days(larder: dict[str, float], occ: int) -> float:
    need = T.UNITS_PER_PERSON_REAL_DAY * max(1, occ)
    return min(larder["water"], larder["calories"], larder["wood"]) / need


def _maybe_ruin(session: dict[str, Any]) -> None:
    b = session["bunker"]
    days = session["world"]["real_hours_total"] / 24.0
    if days < T.RUIN_AFTER_DAYS:
        return
    supply = _min_supply_days(b["larder"], b["occupants"])
    if supply < T.THIN_SUPPLY_DAYS:
        b["ruin"] = True


def _start_forage(session: dict[str, Any], cmd: dict[str, Any]) -> None:
    if not session["loadout"]["alive"]:
        raise ValueError("dead loadout cannot forage")
    if session["bunker"]["ruin"]:
        raise ValueError("ruined hole: sortie blocked")
    approach = str(cmd.get("approach", "forage")).lower()
    if approach not in APPROACHES:
        raise ValueError("approach is silent|forage|tactical")
    session["loadout"]["hatch_open"] = True
    session["surface"] = "decision_tree"
    session["tactical"] = None
    session["tree"] = {
        "kind": "forage",
        "approach": approach,
        "resolved": False,
        "tells": _forage_tells(session, approach),
        "contact": False,
    }


def _forage_tells(session: dict[str, Any], approach: str) -> list[str]:
    # Observe, do not instruct. Same sky, same tells.
    tells: list[str] = []
    if session["world"]["is_day"]:
        tells.append("hosts_sluggish")
    else:
        tells.append("dark")
    if approach == "forage":
        tells.append("plant_sign")
    if approach == "silent":
        tells.append("quiet")
    if approach == "tactical":
        tells.append("ready_to_strike")
    return tells


def _resolve_forage(session: dict[str, Any]) -> None:
    tree = session["tree"]
    if not tree or tree.get("resolved"):
        raise ValueError("no open forage tree")
    approach = tree["approach"]
    # Session cost: resolved work spends an afternoon of world time (sky + loadout).
    _advance_sky(session, T.FORAGE_AFTERNOON_HOURS)
    _tax_loadout(session, T.FORAGE_AFTERNOON_HOURS)
    # Contact on a loud tactical forage in the dark — one host, not a catalog.
    contact = approach == "tactical" and not session["world"]["is_day"]
    tree["resolved"] = True
    tree["contact"] = contact
    if contact:
        _begin_tactical(session, detected=True)
        return
    # Phase 1 shelf: regional forage as one generic plant, not a binder.
    item = {"id": "forage-plant-1", "kind": "plant", "qty": 1}
    session["loadout"]["carried"].append(item)
    tree["yield"] = item
    session["surface"] = "city_board"


def _tax_loadout(session: dict[str, Any], hours: float) -> None:
    if not session["loadout"]["hatch_open"]:
        return
    m = session["loadout"]["meters"]
    m["fatigue"] += hours * 0.05
    m["hunger"] += hours * 0.05
    m["hydration"] += hours * 0.05
    if not session["world"]["is_day"]:
        m["sleep_debt"] += hours * 0.05


def _begin_tactical(session: dict[str, Any], detected: bool) -> None:
    is_day = session["world"]["is_day"]
    session["surface"] = "tactical_board"
    session["tactical"] = {
        "host": {
            "gen": 1,
            "alive": True,
            "head": True,
            "sluggish": bool(is_day),
            "glow": False,
            "glow_minutes": 0.0,
            "fed_on": "starch_sugar",
        },
        "behind": False,
        "detected": detected,
        "noise": False,
        "player_alive": True,
    }
    session["tree"] = session["tree"] or {}
    session["tree"]["contact"] = True


def _tactical_act(session: dict[str, Any], cmd: dict[str, Any]) -> None:
    if session["tactical"] is None:
        if session.get("tree") and session["tree"].get("contact"):
            _begin_tactical(session, detected=True)
        else:
            _begin_tactical(session, detected=False)
    tac = session["tactical"]
    act = str(cmd.get("act", ""))
    host = tac["host"]
    if act == "sneak":
        tac["behind"] = True
        tac["detected"] = False
        return
    if act == "shine_light":
        # Same light, same result. Not a tutorial stun button.
        host["glow"] = True
        host["glow_minutes"] = T.GLOW_MINUTES
        if session["world"]["is_day"]:
            host["sluggish"] = True
        return
    if act == "body_hit":
        host["wounded"] = True
        # Body hits do not equal dead.
        if not tac["behind"]:
            tac["detected"] = True
            _host_may_kill(session)
        return
    if act == "crush_head":
        if not host["alive"]:
            return
        if tac["behind"]:
            host["alive"] = False
            host["head"] = False
            tac["player_alive"] = True
            return
        tac["detected"] = True
        _host_may_kill(session)
        return
    if act == "fire":
        # Guns are not the teaching weapon; firing is noise.
        tac["noise"] = True
        tac["detected"] = True
        _host_may_kill(session)
        return
    raise ValueError("act is sneak|shine_light|body_hit|crush_head")


def _host_may_kill(session: dict[str, Any]) -> None:
    tac = session["tactical"]
    host = tac["host"]
    if not host["alive"] or not tac["player_alive"]:
        return
    # Surround / engage: Gen 1 beats a lone club if not a head-kill from behind.
    _apply_death(session)


def _apply_death(session: dict[str, Any]) -> None:
    """Body dies. Bunker, stores, scores remain. Carried becomes corpse loot."""
    loadout = session["loadout"]
    carried = list(loadout["carried"])
    session["corpse"] = {
        "face_id": loadout["face_id"],
        "loot": carried,
        "nft_burn": "dormant",
    }
    loadout["alive"] = False
    loadout["carried"] = []
    loadout["hatch_open"] = False
    session["npc_ties"] = []
    session["tactical"] = session.get("tactical") or {}
    session["tactical"]["player_alive"] = False
    # New face, same bunker (canon_hub).
    n = int(loadout["face_id"].split("-")[-1]) + 1
    loadout["face_id"] = f"face-{n}"
    loadout["alive"] = True
    loadout["meters"] = {
        "fatigue": 0.0,
        "hunger": 0.0,
        "hydration": 0.0,
        "sleep_debt": 0.0,
    }
    loadout["carried"] = [{"id": f"club-{n}", "kind": "club", "qty": 1}]
    session["surface"] = "bunker_schematic"
    session["tree"] = None
    session["tactical"] = None
