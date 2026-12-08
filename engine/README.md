# Days End engine — Phase 1 packet 20260905-01

Server is the book. Mobile graphic clients (Unity, Godot, or other) speak **JSON commands** and read **JSON state**. No graphic toolkit lives here.

## Canon

`../Notes_overview/canon_*.txt`. Do not resume `../archive/pre_canon_2026-09-05/`.

Sky 1:1. Larder real-time with casual mercy. Session cost = resolved work. Catalogs closed. No alliance. No 25:1 day. No P2W. No identity store.

## Run tests

```
python3 -m pytest -q
python3 -m compileall -q days_end
```

## Commands

`{"cmd":"state"}`
`{"cmd":"tick","real_hours":24}` — unattended sky + larder
`{"cmd":"tick","real_hours":0.25,"presence":true}` — menu presence; pantry not vacuumed
`{"cmd":"open_hatch"}` / `{"cmd":"close_hatch"}`
`{"cmd":"start_forage","approach":"forage"}` — silent|forage|tactical
`{"cmd":"resolve_forage"}`
`{"cmd":"tactical_act","act":"sneak"}` — sneak|shine_light|body_hit|crush_head
`{"cmd":"store_carried"}`

Surfaces: `bunker_schematic` | `city_board` | `decision_tree` | `tactical_board`

Rates in `days_end/tunables.py` are **not canon** (pile names are).

## Private text console (DOS)

Same pattern as the Hermes dashboard (`127.0.0.1:9119`): loopback only.
Forward with the same SSH/Termius local tunnel, port **9120**.

```
cd "/root/Games/Days End/engine"
python3 -m days_end.console
```

Token is **not** in git. File: `engine/.console_token` (mode 600).
The page asks for that token once, then a cookie. Game state never stores it.

Type `help` on the console for controls. Not a fifth camera.

