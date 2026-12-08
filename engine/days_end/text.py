"""DOS-style lines -> engine JSON. Test harness, not a fifth camera."""

from __future__ import annotations

from typing import Any

HELP = """DAYS END — text harness (controls only)
  look                 status
  hatch                open city board
  home                 bunker schematic
  store                put carried in the hole
  forage [silent|forage|tactical]
  go                   resolve the tree
  sneak  light  hit  crush
  wait <hours>         presence (pantry stays)
  away <days>          unattended larder tick
  reset                new hole (test only)
  help
This is not the product UI. Four surfaces still apply.
"""


def parse_line(line: str) -> dict[str, Any]:
    """Map one typed line to a JSON command. Unknown fails closed."""
    parts = (line or "").strip().lower().split()
    if not parts:
        return {"cmd": "state"}
    verb = parts[0]
    arg = parts[1] if len(parts) > 1 else ""
    if verb in ("look", "l", "status"):
        return {"cmd": "state"}
    if verb in ("help", "?"):
        return {"cmd": "_help"}
    if verb in ("hatch", "open"):
        return {"cmd": "open_hatch"}
    if verb in ("home", "close", "bunker"):
        return {"cmd": "close_hatch"}
    if verb == "store":
        return {"cmd": "store_carried"}
    if verb == "forage":
        approach = arg if arg in ("silent", "forage", "tactical") else "forage"
        return {"cmd": "start_forage", "approach": approach}
    if verb in ("go", "resolve"):
        return {"cmd": "resolve_forage"}
    if verb in ("sneak", "hide"):
        return {"cmd": "tactical_act", "act": "sneak"}
    if verb == "light":
        return {"cmd": "tactical_act", "act": "shine_light"}
    if verb in ("hit", "club"):
        return {"cmd": "tactical_act", "act": "body_hit"}
    if verb == "crush":
        return {"cmd": "tactical_act", "act": "crush_head"}
    if verb == "wait":
        hours = float(arg) if arg else 0.25
        return {"cmd": "tick", "real_hours": hours, "presence": True}
    if verb == "away":
        days = float(arg) if arg else 1.0
        return {"cmd": "tick", "real_hours": days * 24.0, "presence": False}
    if verb == "reset":
        return {"cmd": "_reset"}
    raise ValueError(f"unknown line {verb!r}")


def render(state: dict[str, Any]) -> str:
    """Plain-text snapshot. Observe; do not instruct."""
    w = state["world"]
    b = state["bunker"]
    lo = state["loadout"]
    light = "DAY" if w["is_day"] else "NIGHT"
    lines = [
        f"DAYS END  day {w['day']}  {w['hour']:05.2f}h  {light}  sky=1:1",
        f"surface: {state['surface']}",
        f"{b['name']}  ruin={b['ruin']}  occupants={b['occupants']}",
        (
            f"larder  water={b['larder']['water']:.1f}  "
            f"cal={b['larder']['calories']:.1f}  "
            f"wood={b['larder']['wood']:.1f}  "
            f"hygiene={b['larder']['hygiene']:.2f}"
        ),
        f"face {lo['face_id']}  hatch={'open' if lo['hatch_open'] else 'shut'}",
        f"carried: {_items(lo['carried'])}",
        f"stores:  {_items(b['stores'])}",
        (
            f"scores  trust={b['scores']['trust']:.0f}  "
            f"bad_actor={b['scores']['bad_actor']:.0f}"
        ),
    ]
    if lo["hatch_open"]:
        m = lo["meters"]
        lines.append(
            "loadout  "
            f"fatigue={m['fatigue']:.2f} hunger={m['hunger']:.2f} "
            f"hydration={m['hydration']:.2f} sleep_debt={m['sleep_debt']:.2f}"
        )
    tree = state.get("tree")
    if tree:
        tells = ",".join(tree.get("tells") or [])
        lines.append(
            f"tree  {tree.get('kind')} {tree.get('approach')} "
            f"resolved={tree.get('resolved')} contact={tree.get('contact')} "
            f"tells={tells}"
        )
    tac = state.get("tactical")
    if tac and tac.get("host"):
        h = tac["host"]
        lines.append(
            f"host gen{h.get('gen')} alive={h.get('alive')} "
            f"head={h.get('head')} sluggish={h.get('sluggish')} "
            f"glow={h.get('glow')} behind={tac.get('behind')}"
        )
    corpse = state.get("corpse")
    if corpse:
        lines.append(
            f"corpse {corpse.get('face_id')} loot={_items(corpse.get('loot') or [])}"
        )
    return "\n".join(lines)


def _items(items: list[dict[str, Any]]) -> str:
    if not items:
        return "(none)"
    return ", ".join(f"{i.get('kind')}x{i.get('qty', 1)}" for i in items)
