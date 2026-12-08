# Add at top
import jwt  # pip install pyjwt
import time

# Secret key (store in .env in production!)
HANDOFF_SECRET = "your-very-long-random-secret-key-here-32+chars"  # Change this!

def secure_handoff_to_marketplace(self, player_id: str, item_data: Dict) -> Dict:
    """
    Secure handoff using JWT (HS256) with expiration and integrity.
    """
    # Prepare payload (include minimal data + expiration)
    payload = {
        "sub": player_id,                       # Subject = player ID
        "iat": int(time.time()),                # Issued at
        "exp": int(time.time()) + HANDOFF_TOKEN_TTL,  # Expires in 60 seconds
        "item_hash": hash_item_data(item_data), # Integrity check (optional)
        "scope": "marketplace_trade"            # Restrict usage
    }

    # Generate signed JWT
    token = jwt.encode(payload, HANDOFF_SECRET, algorithm="HS256")

    handoff_url = f"{MARKETPLACE_URL}/trade?token={token}&player_id={player_id}"

    # Security log (in production, use proper logging)
    print(f"[SECURE HANDOFF] Player {player_id} → Marketplace | Token TTL: {HANDOFF_TOKEN_TTL}s")

    return {
        "success": True,
        "handoff_url": handoff_url,
        "token": token,  # For logging/debug; do NOT expose in prod response
        "token_ttl": HANDOFF_TOKEN_TTL,
        "note": "JWT (HS256) signed handoff - secure & time-limited"
    }

def verify_marketplace_handoff_token(token: str) -> Optional[Dict]:
    """
    Marketplace/neutral zone side: Verify incoming token
    """
    try:
        payload = jwt.decode(token, HANDOFF_SECRET, algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        return None  # Token expired
    except jwt.InvalidTokenError:
        return None  # Tampered or invalid
    return None

# Helper for item integrity (optional)
def hash_item_data(item_data: Dict) -> str:
    import hashlib
    import json
    data_str = json.dumps(item_data, sort_keys=True)
    return hashlib.sha256(data_str.encode()).hexdigest()

"""
server/logic/server_network.py
Node-based server network logic for Days End
Each city is a node server connected to the primary server.
Tracks activity, overrun risk, pressure propagation, and full reset.
Includes hardiness zones for plant/animal/item allocation.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional



# =============================================================================
# Constants
# =============================================================================

# Thresholds
NODE_MIN_ACTIVITY = 1000.0          # Minimum activity to avoid overrun (users or equivalent)
PRESSURE_MULTIPLIER_FAILED_NODE = 1.2  # +20% creep penalty per failed node (distributed)
FULL_RESET_THRESHOLD = 0.0          # If all nodes dead, trigger reset

# Hardiness zone lookup (city → average USDA zone)
CITY_TO_ZONE = {
    # USA
    "New York": 7.0,
    "Chicago": 5.5,
    "Los Angeles": 10.0,
    "Dallas": 8.0,

    # Russia
    "Moscow": 5.0,
    "Saint Petersburg": 5.0,
    "Chelyabinsk": 4.0,
    "Kazan": 5.0,

    # China
    "Beijing": 6.5,
    "Guangzhou": 9.5,
    "Chongqing": 8.5,
    "Shanghai": 8.5,

    # Brazil
    "Sao Paulo": 10.0,
    "Brasilia": 10.0,
    "Porto Alegre": 9.5,

    # Iran
    "Tehran": 7.5,
    "Mashhad": 7.0,

    # Israel
    "Jerusalem": 9.5,
    "Haifa": 10.0,

    # Nigeria
    "Lagos": 11.5,
    "Ibadan": 11.5,
    "Benin City": 11.5,
    "Port Harcourt": 11.5,

    # Japan
    "Tokyo": 8.5,
    "Osaka": 8.5,
    "Kyoto": 8.0,
    "Kobe": 8.5,

    # Thailand
    "Bangkok": 11.5,
    "Chiang Mai": 10.5,
    "Pattaya": 11.5,
    "Ayutthaya": 11.5,

    # Greece
    "Athens": 9.5,

    # Italy
    "Rome": 9.0,

    # France
    "Paris": 8.0,

    # Spain
    "Madrid": 8.5,

    # England
    "London": 8.5,

    # Argentina
    "Buenos Aires": 9.5,

    # Vietnam
    "Hanoi": 9.5,
    "Ho Chi Minh City": 11.0,
    "Da Nang": 10.5,

    # Philippines
    "Manila": 12.0,
    "Quezon City": 12.0,
    "Davao City": 12.0,

    # Mexico
    "Mexico City": 9.5,
    "Guadalajara": 10.0,
    "Puebla": 9.5,
    "Monterrey": 9.0,

    # Canada
    "Toronto": 6.0,

    # Egypt
    "Cairo": 9.5,
    "Alexandria": 10.0,

    # Morocco
    "Casablanca": 10.0,
    "Marrakesh": 9.5,

    # Algeria
    "Algiers": 9.5,
    "Oran": 9.5,

    # Lebanon
    "Beirut": 10.0,

    # Saudi Arabia
    "Riyadh": 9.5,
    "Jeddah": 10.5,
}

# Estimated user base notes (for reference - not runtime data)
# These are rough 2025-2026 projections based on mobile gaming + P2E/crypto adoption
# High crypto interest (e.g., Philippines, Nigeria, Vietnam) boosts P2E potential
USER_ESTIMATES_COMMENTS = """
Estimated active players per country (conservative indie launch):
- USA: 4-6M (high spending, NFT interest)
- China: 5-10M (massive base, restricted crypto)
- Brazil: 2-4M (strong P2E, 21% crypto adoption)
- Nigeria: 1-3M (high P2E, 19% crypto)
- Philippines: 1.5-3M (Axie hub, 22% crypto)
- Vietnam: 1.5-3M (43 min sessions, 21% crypto)
- Japan: 2-4M (high mobile revenue)
- Thailand: 1-2M (17.5% crypto)
- Saudi Arabia: 2-4M (Vision 2030, $1.2B gaming revenue)
- Egypt: 1-2M (MENA leader)
- Others: 0.2-1M each (Lebanon, Morocco, Algeria lower but diaspora potential)
Total projected launch users: 1-5M (scalable)
"""

# =============================================================================
# Node & Server Models
# =============================================================================

@dataclass
class ServerNode:
    city: str
    country: str
    hardiness_zone: float           # USDA zone average
    activity: float = 0.0           # Current player activity / equivalent
    is_alive: bool = True           # False = overrun

    def get_zone(self) -> float:
        return self.hardiness_zone


@dataclass
class PrimaryServer:
    nodes: List[ServerNode] = None

    def __post_init__(self):
        if self.nodes is None:
            self.nodes = []
            self._initialize_nodes()

    def _initialize_nodes(self):
        """Populate with the 45-city list and zones."""
        city_data = [
            ("New York", "USA", 7.0),
            ("Chicago", "USA", 5.5),
            ("Los Angeles", "USA", 10.0),
            ("Dallas", "USA", 8.0),
            ("Moscow", "Russia", 5.0),
            ("Saint Petersburg", "Russia", 5.0),
            ("Chelyabinsk", "Russia", 4.0),
            ("Kazan", "Russia", 5.0),
            ("Beijing", "China", 6.5),
            ("Guangzhou", "China", 9.5),
            ("Chongqing", "China", 8.5),
            ("Shanghai", "China", 8.5),
            ("Sao Paulo", "Brazil", 10.0),
            ("Brasilia", "Brazil", 10.0),
            ("Porto Alegre", "Brazil", 9.5),
            ("Tehran", "Iran", 7.5),
            ("Mashhad", "Iran", 7.0),
            ("Jerusalem", "Israel", 9.5),
            ("Haifa", "Israel", 10.0),
            ("Lagos", "Nigeria", 11.5),
            ("Ibadan", "Nigeria", 11.5),
            ("Benin City", "Nigeria", 11.5),
            ("Port Harcourt", "Nigeria", 11.5),
            ("Tokyo", "Japan", 8.5),
            ("Osaka", "Japan", 8.5),
            ("Kyoto", "Japan", 8.0),
            ("Kobe", "Japan", 8.5),
            ("Bangkok", "Thailand", 11.5),
            ("Chiang Mai", "Thailand", 10.5),
            ("Pattaya", "Thailand", 11.5),
            ("Ayutthaya", "Thailand", 11.5),
            ("Athens", "Greece", 9.5),
            ("Rome", "Italy", 9.0),
            ("Paris", "France", 8.0),
            ("Madrid", "Spain", 8.5),
            ("London", "England", 8.5),
            ("Buenos Aires", "Argentina", 9.5),
            ("Hanoi", "Vietnam", 9.5),
            ("Ho Chi Minh City", "Vietnam", 11.0),
            ("Da Nang", "Vietnam", 10.5),
            ("Manila", "Philippines", 12.0),
            ("Quezon City", "Philippines", 12.0),
            ("Davao City", "Philippines", 12.0),
            ("Mexico City", "Mexico", 9.5),
            ("Guadalajara", "Mexico", 10.0),
            ("Puebla", "Mexico", 9.5),
            ("Monterrey", "Mexico", 9.0),
            ("Toronto", "Canada", 6.0),
            ("Cairo", "Egypt", 9.5),
            ("Alexandria", "Egypt", 10.0),
            ("Casablanca", "Morocco", 10.0),
            ("Marrakesh", "Morocco", 9.5),
            ("Algiers", "Algeria", 9.5),
            ("Oran", "Algeria", 9.5),
            ("Beirut", "Lebanon", 10.0),
            ("Riyadh", "Saudi Arabia", 9.5),
            ("Jeddah", "Saudi Arabia", 10.5),
        ]

        for city, country, zone in city_data:
            self.nodes.append(ServerNode(city=city, country=country, hardiness_zone=zone))

    def get_node(self, city: str) -> Optional[ServerNode]:
        return next((n for n in self.nodes if n.city == city), None)

    def get_zone_for_city(self, city: str) -> Optional[float]:
        """Lookup hardiness zone for item/plant/animal allocation."""
        node = self.get_node(city)
        return node.hardiness_zone if node else None

    def update_node_activity(self, city: str, delta: float):
        """Increase/decrease node activity (e.g., player logins, missions)."""
        node = self.get_node(city)
        if node:
            node.activity += delta
            node.activity = max(0.0, node.activity)

    def check_overrun(self):
        """Check for node overruns and propagate pressure."""
        alive_nodes = [n for n in self.nodes if n.is_alive]
        failed_count = 0

        for node in self.nodes:
            if node.activity < NODE_MIN_ACTIVITY:
                node.is_alive = False
                failed_count += 1
                print(f"[OVERRUN] Node {node.city} ({node.country}) failed - activity too low.")

        if failed_count > 0:
            # Distribute pressure to alive nodes
            pressure_factor = PRESSURE_MULTIPLIER_FAILED_NODE * (failed_count / max(1, len(alive_nodes)))
            for alive in alive_nodes:
                alive.activity *= (1 / pressure_factor)  # Reduce effective activity
                print(f"Pressure applied to {alive.city}: {pressure_factor:.2f}x")

        # Full reset if all nodes dead
        if len(alive_nodes) == 0:
            self.reset_all()
            print("[GLOBAL RESET] All nodes overrun - server reset triggered.")

    def reset_all(self):
        """Revive all nodes after full wipe."""
        for node in self.nodes:
            node.is_alive = True
            node.activity = 0.0
        print("Server reset complete. All 45 nodes revived.")

    def get_alive_nodes_count(self) -> int:
        return sum(1 for n in self.nodes if n.is_alive)

# =============================================================================
# Quick Test / Demo
# =============================================================================

if __name__ == "__main__":
    print("=== Server Network Test ===\n")

    primary = PrimaryServer()
    print(f"Total nodes initialized: {len(primary.nodes)}")
    print(f"Example zone lookup: {primary.get_zone_for_city('Cairo')} (Cairo, Egypt)")
    print(f"Example zone lookup: {primary.get_zone_for_city('Chicago')} (Chicago, USA)")

    # Simulate activity
    primary.update_node_activity("Chicago", 2000)
    primary.update_node_activity("Riyadh", 800)
    primary.update_node_activity("Beirut", 400)

    print("\nSimulating overrun check...")
    primary.check_overrun()

    print(f"Alive nodes remaining: {primary.get_alive_nodes_count()}")
   
