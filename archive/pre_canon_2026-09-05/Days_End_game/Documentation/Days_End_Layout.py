days-end-game/
├── README.md                # Project overview, setup instructions, architecture diagram (use Draw.io or PlantUML)
├── .gitignore               # Ignore builds, .env, caches
├── requirements.txt         # Python deps for prototype/backend (e.g., fastapi, dataclasses, math)
├── .env                     # Secure file: API keys, DB creds (git-ignored)
├── assets/                  # Game assets (images, sounds, models) - versioned or external CDN for mobile
│   ├── images/              # Sprites for items, aliens, maps
│   ├── audio/               # Sounds for combat, foraging
│   └── maps/                # JSON/ tiled maps for zones (e.g., Minneapolis urban ruins)
├── client/                  # Mobile client code (Unity or Godot project)
│   ├── src/                 # Core scripts
│   │   ├── main.cs          # Unity entry (or main.gd in Godot) - bootstraps game loop
│   │   ├── ui/              # UI scripts (e.g., inventory screen, alliance chat)
│   │   │   └── InventoryUI.cs
│   │   ├── player/          # Player-related (expertise, stats)
│   │   │   └── PlayerController.cs
│   │   ├── items/           # Item rendering/logic
│   │   │   └── ItemManager.cs
│   │   ├── missions/        # Mission/activity handlers
│   │   │   └── MissionSystem.cs
│   │   ├── npcs/            # NPC AI/interactions
│   │   │   └── NPCManager.cs
│   │   ├── alliance/        # Alliance UI/sync
│   │   │   └── AllianceHandler.cs
│   │   ├── bunker/          # Bunker simulation/UI
│   │   │   └── BunkerManager.cs
│   │   └── network/         # Client-server comms (e.g., HTTP/WebSockets)
│   │       └── NetworkClient.cs
│   ├── scenes/              # Unity/Godot scenes (e.g., world map, bunker interior)
│   └── tests/               # Unit tests for client logic
├── server/                  # Backend server (Python API)
│   ├── main.py              # Entry point: Runs the server (e.g., FastAPI app)
│   ├── config.py            # Loads .env, constants (e.g., DB URL)
│   ├── models/              # Data models (e.g., Pydantic for validation)
│   │   ├── player.py        # Player model (expertise, inventory)
│   │   ├── alliance.py      # Alliance model (members, freeloaders)
│   │   ├── npc.py           # NPC model (rarity, expertise)
│   │   ├── item.py          # Item base classes
│   │   ├── bunker.py        # Bunker state
│   │   └── server_state.py  # Global server (creep, phases)
│   ├── logic/               # Core game logic modules
│   │   ├── expertise.py     # Expertise calcs, sims
│   │   ├── items.py         # Item generation, crafting, foraging
│   │   ├── missions.py      # Mission resolution, risks
│   │   ├── alliances.py     # Freeloader detection, bonuses
│   │   ├── npcs.py          # Discovery, growth, stacking
│   │   ├── bunkers.py       # Resource drain, health updates
│   │   ├── phases.py        # Phase transitions, creep advance
│   │   └── maps.py          # Map generation/loading, zones
│   ├── api/                 # API endpoints (e.g., FastAPI routers)
│   │   ├── routes.py        # Main router: /players, /alliances, etc.
│   │   ├── auth.py          # Player login/security (JWT/OAuth)
│   │   └── sync.py          # Real-time sync (WebSockets for alliances)
│   ├── data/                # Databases/scripts (e.g., SQLite for dev, PostgreSQL prod)
│   │   ├── db.py            # DB connection (SQLAlchemy)
│   │   ├── migrations/      # Schema changes (Alembic)
│   │   └── seeds.py         # Initial data (e.g., item lists)
│   └── tests/               # Server unit/integration tests
├── docs/                    # Design docs, diagrams
│   └── architecture.md      # High-level overview
└── tools/                   # Scripts for sims (e.g., your consolidated Python)
    └── simulator.py         # Monte Carlo, balance tests