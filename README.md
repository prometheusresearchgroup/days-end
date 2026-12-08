# Days End

An original post-apocalyptic survival strategy game, in early development.

A comet's vapour seeds the atmosphere with alien nematodes that take over their human hosts.
Around 1% of people are genetically immune — and the hosts want to know why. You hold a bunker,
send work out from it into a ruined city, and fight turn-based encounters when it goes wrong.
Death is permanent: a new survivor inherits your hideout and everything stored there, while the gear
you carried is left where you fell.

## Design

The game is designed canon-first. `Notes_overview/canon_*.txt` holds the locked decisions; the
other notes are the design history that led to them.

- **Four surfaces, no free camera:** bunker schematic → city board → decision trees (tasks) →
  tactical board (turn-based encounters).
- **Real-time clocks:** the sky runs 1:1 with real time; a larder that spoils in real time,
  with "casual mercy" for players who step away.
- **Hosts** are weakened by light, glow faintly after being lit, and die only to a severed or
  crushed head.
- **Permadeath with inheritance**, no pay-to-win.

## The engine (`engine/`)

Phase 1 is a server-side engine: **the server is the book**. Any graphical client (Unity, Godot,
mobile) sends JSON commands and reads JSON state; no graphics toolkit lives in the engine.

```bash
cd engine
python3 -m pytest -q        # 28 tests: clocks, forage, gate, host death, console, text, API
```

Example commands: `{"cmd":"state"}`, `{"cmd":"tick","real_hours":24}`,
`{"cmd":"start_forage","approach":"forage"}`, `{"cmd":"tactical_act","act":"sneak"}`.
See `engine/README.md` and `engine/MAP.md`.

Rates in `days_end/tunables.py` are placeholders, not canon.

## Repository layout

| Path | Contents |
|---|---|
| `engine/` | Phase 1 engine, tests, build packets used to scope AI-assisted work |
| `Notes_overview/` | Canon files and design notes |
| `Stats.txt`, `starting_zones.txt` | Character stats and starting areas |
| `archive/pre_canon_2026-09-05/` | The earlier prototype, kept for history — **superseded**, not built on |

## Status

Early and slow-moving: a side project. Built with AI coding assistants working from scoped
packets against the canon files; design and direction are mine.
