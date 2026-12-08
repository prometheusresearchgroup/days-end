import random
from server.models.item import PlantItem, PLANTS, PropertyType

def filter_by_zone(items: List[PlantItem], zone: int) -> List[PlantItem]:
    return [item for item in items if zone in item.cultivation_zones]

def simulate_foraging(expertise: float = 100.0, zone: int = 5) -> Optional[Dict]:
    candidates = filter_by_zone(PLANTS, zone)
    if not candidates:
        return None
    weights = [6 - item.ease for item in candidates]
    selected = random.choices(candidates, weights=weights)[0]
    success_chance = min(1.0, 0.7 + (expertise - 100) / 200)
    if random.random() < success_chance:
        return {
            'name': selected.name,
            'properties': {k.name: v for k, v in selected.properties.items()}
        }
    return None

def simulate_crafting(expertise: float = 100.0, difficulty: int = 3) -> bool:
    success_chance = min(1.0, 0.7 + (expertise - 100) / 200 - (difficulty * 0.05))
    return random.random() < success_chance

# (Add hunt, yield calcs, etc.)
# Gap: Integrate with player inventory updates; add rarity boosts.

"""
server/logic/items.py
Updated with spawnable items helper for zones
"""

# ... (existing imports and functions like simulate_foraging, etc.)

from server.models.plants import PLANTS, PlantItem
from server.models.mushrooms import MUSHROOMS, MushroomItem
from server.models.animals import ANIMALS, AnimalItem
from typing import Dict, List, Any

def get_spawnable_items_for_zone(zone: float) -> Dict[str, List[Dict[str, Any]]]:
    """
    Returns items that can spawn/forage/hunt in the given USDA hardiness zone.
    
    Args:
        zone (float): Average USDA zone for the location (e.g., 7.5)
        
    Returns:
        Dict with keys: 'plants', 'mushrooms', 'animals'
        Each value is a list of matching items (with name, properties, etc.)
    """
    result = {
        "plants": [],
        "mushrooms": [],
        "animals": []
    }

    # Helper to check if zone is in range (allow ±1.5 tolerance for realism)
    def zone_matches(item_zones: List[int] | List[Habitat], target_zone: float) -> bool:
        if isinstance(item_zones[0], int):  # Plants/Mushrooms (USDA zones)
            return any(abs(z - target_zone) <= 1.5 for z in item_zones)
        else:  # Animals (habitats)
            # For now, habitat matching is simple; can be refined later
            return True  # Placeholder - expand with habitat-to-zone mapping if needed

    # Filter plants
    for plant in PLANTS:
        if zone_matches(plant.cultivation_zones, zone):
            result["plants"].append({
                "name": plant.name,
                "properties": {k.value: v for k, v in plant.properties.items()},
                "ease": plant.ease,
                "zone_match": "Yes"
            })

    # Filter mushrooms
    for mushroom in MUSHROOMS:
        if zone_matches(mushroom.cultivation_zones, zone):
            result["mushrooms"].append({
                "name": mushroom.name,
                "properties": {k.value: v for k, v in mushroom.properties.items()},
                "ease": mushroom.ease,
                "zone_match": "Yes"
            })

    # Filter animals (habitat-based, not strict zone; can refine later)
    for animal in ANIMALS:
        # Simple zone-based filtering example: tropical animals in 10+, temperate in 5-9, etc.
        if (zone >= 10 and any(h in [Habitat.RIVER_LAKE, Habitat.COASTAL] for h in animal.habitats)) or \
           (5 <= zone < 10 and any(h in [Habitat.FOREST, Habitat.PLAINS] for h in animal.habitats)) or \
           (zone < 5 and Habitat.ARCTIC in animal.habitats):
            result["animals"].append({
                "name": animal.name,
                "calories_per_kg": animal.calories_per_kg,
                "fat_yield_kg": animal.fat_yield_kg,
                "hunt_difficulty": animal.hunt_difficulty,
                "zone_match": "Yes (habitat)"
            })

    return result


# =============================================================================
# Quick Test / Demo
# =============================================================================

if __name__ == "__main__":
    print("=== Spawnable Items Test ===\n")

    # Test temperate zone (e.g., Chicago ~5.5)
    print("Spawnable in Zone 5.5 (temperate, e.g., Chicago):")
    spawn_5 = get_spawnable_items_for_zone(5.5)
    print(f"Plants: {len(spawn_5['plants'])}")
    print(f"Mushrooms: {len(spawn_5['mushrooms'])}")
    print(f"Animals: {len(spawn_5['animals'])}")
    if spawn_5["plants"]:
        print("Example plant:", spawn_5["plants"][0]["name"])

    # Test tropical zone (e.g., Manila ~12.0)
    print("\nSpawnable in Zone 12.0 (tropical, e.g., Manila):")
    spawn_12 = get_spawnable_items_for_zone(12.0)
    print(f"Plants: {len(spawn_12['plants'])}")
    print(f"Mushrooms: {len(spawn_12['mushrooms'])}")
    print(f"Animals: {len(spawn_12['animals'])}")
