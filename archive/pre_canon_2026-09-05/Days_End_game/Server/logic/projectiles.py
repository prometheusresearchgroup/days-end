"""
server/logic/projectiles.py
Projectile and ammunition logic for Days End
Handles firing, ammo consumption, and recovery rates for projectiles (arrows, bolts, stones, bullets).
Integrates with weapon models (reusable_projectiles, assault_rifles, pistols, etc.).
Recovery for reusable ammo (Phase 1 focus: arrows/bolts/stones).
Ammo scarcity: bullets non-recoverable, limited stock.
"""

import random
from typing import Dict, Optional, Tuple

# Import relevant weapon models (adjust paths)
from server.models.reusable_projectiles import REUSABLE_WEAPONS, ReusableProjectileWeaponItem, AmmoType
from server.models.assault_rifles import ASSAULT_RIFLES, AssaultRifleItem
from server.models.pistols import PISTOLS, PistolItem
from server.models.hunting_rifles import HUNTING_RIFLES, HuntingRifleItem

# =============================================================================
# Constants
# =============================================================================

# Recovery rates (0.0–1.0 probability)
RECOVERY_RATE = {
    AmmoType.ARROW: 0.70,      # High recovery if not broken
    AmmoType.BOLT: 0.65,       # Crossbow bolts slightly less
    AmmoType.STONE: 0.90,      # Stones easy to find/reuse
    AmmoType.SLING_BULLET: 0.85,  # Lead/metal bullets reusable if found
    "bullet": 0.00             # Fired bullets non-recoverable (brass casing sometimes, but not implemented here)
}

# Break chance on miss or hit (for reusable)
BREAK_CHANCE_ON_MISS = 0.10
BREAK_CHANCE_ON_HIT = 0.30

# Ammo scarcity multipliers (Phase 1: low find rate)
AMMO_SCARCITY_FACTOR = {
    "Phase 1": 0.20,           # 20% chance to find ammo in ruins
    "Phase 2": 0.35,
    # ... add per phase
}

# =============================================================================
# Helper Functions
# =============================================================================

def get_weapon_ammo_type(weapon) -> Optional[str]:
    """
    Get ammo type for any weapon instance.
    Supports reusable, rifles, pistols.
    """
    if isinstance(weapon, ReusableProjectileWeaponItem):
        return weapon.ammo_type.value
    elif isinstance(weapon, AssaultRifleItem) or isinstance(weapon, HuntingRifleItem) or isinstance(weapon, PistolItem):
        return "bullet"  # Firearms use non-reusable bullets
    return None


def has_ammo(inventory: List[Dict], ammo_type: str, quantity: int = 1) -> bool:
    """
    Check if player has sufficient ammo in inventory.
    """
    for item in inventory:
        if item.get('type') == 'ammo' and item.get('ammo_type') == ammo_type:
            if item.get('quantity', 0) >= quantity:
                return True
    return False


def consume_ammo(inventory: List[Dict], ammo_type: str, quantity: int = 1) -> bool:
    """
    Consume ammo from inventory on fire.
    Returns True if successful.
    """
    for item in inventory:
        if item.get('type') == 'ammo' and item.get('ammo_type') == ammo_type:
            item['quantity'] -= quantity
            if item['quantity'] <= 0:
                inventory.remove(item)
            return True
    return False


def attempt_recovery(ammo_type: str, was_hit: bool = False) -> Tuple[bool, str]:
    """
    Attempt to recover reusable ammo after shot.
    - Recovery rate from constants
    - Break chance if missed or hit
    Returns (recovered: bool, message: str)
    """
    recovery_chance = RECOVERY_RATE.get(ammo_type, 0.0)
    break_chance = BREAK_CHANCE_ON_MISS if not was_hit else BREAK_CHANCE_ON_HIT
    
    if random.random() < break_chance:
        return False, f"Ammo ({ammo_type}) broken/lost - not recoverable"
    
    if random.random() < recovery_chance:
        return True, f"Ammo ({ammo_type}) recovered successfully"
    return False, f"Ammo ({ammo_type}) lost in terrain - not found"


def fire_weapon(
    weapon,
    player_inventory: List[Dict],
    phase: str = "Phase 1",
    is_hit: bool = True  # Assume hit for recovery calc; can be from combat logic
) -> Tuple[bool, str, Optional[Dict]]:
    """
    Simulate firing a weapon.
    - Check/consume ammo
    - For reusable: attempt recovery
    - For bullets: scarcity factor limits resupply (not implemented here)
    Returns (success: bool, message: str, recovery_result: Optional[Dict])
    """
    ammo_type = get_weapon_ammo_type(weapon)
    if not ammo_type:
        return False, "Unknown weapon type - cannot fire", None
    
    if not has_ammo(player_inventory, ammo_type):
        return False, f"No ammo available for {ammo_type}", None
    
    consume_ammo(player_inventory, ammo_type)
    
    # Scarcity check for bullets (future: limit resupply rolls)
    if ammo_type == "bullet" and random.random() > AMMO_SCARCITY_FACTOR.get(phase, 1.0):
        msg = "Fired successfully, but ammo scarcity - hard to resupply"
    else:
        msg = "Fired successfully"
    
    recovery = None
    if ammo_type in RECOVERY_RATE and RECOVERY_RATE[ammo_type] > 0:
        recovered, rec_msg = attempt_recovery(ammo_type, was_hit=is_hit)
        msg += f" | {rec_msg}"
        if recovered:
            add_to_inventory(player_inventory, ammo_type, 1)
        recovery = {"recovered": recovered, "message": rec_msg}
    
    return True, msg, recovery


def add_to_inventory(inventory: List[Dict], ammo_type: str, quantity: int = 1):
    """Add recovered or scavenged ammo to inventory."""
    for item in inventory:
        if item.get('type') == 'ammo' and item.get('ammo_type') == ammo_type:
            item['quantity'] += quantity
            return
    inventory.append({'type': 'ammo', 'ammo_type': ammo_type, 'quantity': quantity})


# =============================================================================
# Quick Test / Demo
# =============================================================================

if __name__ == "__main__":
    print("=== Projectile Logic Test ===\n")
    
    # Mock weapon (from reusable_projectiles.py)
    class MockWeapon:
        ammo_type = AmmoType.ARROW

    # Mock inventory
    test_inventory = [
        {'type': 'ammo', 'ammo_type': 'arrow', 'quantity': 5},
        {'type': 'ammo', 'ammo_type': 'bullet', 'quantity': 10}
    ]

    print("Initial inventory:")
    print(test_inventory)
    
    # Fire reusable (arrow)
    success, msg, recovery = fire_weapon(MockWeapon(), test_inventory, phase="Phase 1", is_hit=True)
    print(f"\nFire Arrow: {success} | {msg}")
    if recovery:
        print(recovery)

    # Fire bullet
    class MockRifle:
        pass  # Simulates rifle with bullet ammo

    success, msg, recovery = fire_weapon(MockRifle(), test_inventory, phase="Phase 1")
    print(f"Fire Bullet: {success} | {msg}")

    print("\nFinal inventory:")
    print(test_inventory)