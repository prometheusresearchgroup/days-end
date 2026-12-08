"""
server/logic/crafting.py
Core crafting logic for Days End
Handles ingredient checks, success rolls, production of combined/super items,
and failure outcomes (material waste, injury risk).
Integrates with models: plants, mushrooms, animals, combined_items, super_items.
"""

import random
from typing import Dict, List, Optional, Tuple

# Import databases (assume relative imports or adjust paths)
from server.models.plants import PLANTS, PlantItem
from server.models.mushrooms import MUSHROOMS, MushroomItem
from server.models.animals import ANIMALS, AnimalItem
from server.models.combined_items import COMBINED_ITEMS, CombinedItem
from server.models.super_items import SUPER_ITEMS, SuperItem

# Constants (can move to config.py later)
BASE_CRAFT_SUCCESS = 0.70           # 70% base chance
EXPERTISE_BONUS_PER_10 = 0.05       # +5% per 10% expertise
DIFFICULTY_PENALTY = 0.10           # -10% per difficulty point
TOOL_BONUS = 0.15                   # +15% if proper tool/fire present
INJURY_RISK_ON_FAIL = 0.20          # 20% chance of minor injury on critical fail

# =============================================================================
# Helper Functions
# =============================================================================

def has_ingredients(inventory: List[Dict], required: List[str], quantities: Optional[Dict[str, int]] = None) -> bool:
    """
    Check if player inventory has all required ingredients.
    quantities: optional dict of min amounts needed (default 1 each)
    """
    if quantities is None:
        quantities = {ing: 1 for ing in required}
    
    inv_count = {}
    for item in inventory:
        name = item.get('name')
        qty = item.get('quantity', 1)
        if name in inv_count:
            inv_count[name] += qty
        else:
            inv_count[name] = qty
    
    for ing, need in quantities.items():
        if inv_count.get(ing, 0) < need:
            return False
    return True


def consume_ingredients(inventory: List[Dict], required: List[str], quantities: Optional[Dict[str, int]] = None) -> bool:
    """
    Remove used ingredients from inventory on successful craft.
    Returns True if successful.
    """
    if quantities is None:
        quantities = {ing: 1 for ing in required}
    
    for ing, need in quantities.items():
        remaining = need
        for item in inventory:
            if item['name'] == ing:
                avail = item.get('quantity', 1)
                used = min(avail, remaining)
                item['quantity'] = avail - used
                remaining -= used
                if item['quantity'] <= 0:
                    inventory.remove(item)
                if remaining <= 0:
                    break
        if remaining > 0:
            return False  # Should not happen if has_ingredients checked first
    return True


def calculate_craft_success(expertise: float, difficulty: int, has_tools: bool = False) -> float:
    """
    Compute success probability.
    - Base chance
    - Expertise bonus
    - Difficulty penalty
    - Tool/fire bonus
    """
    chance = BASE_CRAFT_SUCCESS
    chance += (expertise / 100) * EXPERTISE_BONUS_PER_10 * 10
    chance -= (difficulty - 1) * DIFFICULTY_PENALTY
    if has_tools:
        chance += TOOL_BONUS
    return max(0.05, min(0.98, chance))  # Clamp 5%–98%


def add_to_inventory(inventory: List[Dict], item_name: str, quantity: int = 1):
    """Add crafted item to inventory (stack if exists)."""
    for item in inventory:
        if item['name'] == item_name:
            item['quantity'] = item.get('quantity', 1) + quantity
            return
    inventory.append({'name': item_name, 'quantity': quantity})


# =============================================================================
# Main Crafting Functions
# =============================================================================

def attempt_craft_combined(
    player_inventory: List[Dict],
    player_expertise: float,
    combined_item: CombinedItem,
    has_tools: bool = False,           # e.g., fire, workbench
    has_fire: bool = False             # For smoking/fermenting
) -> Tuple[bool, str, Optional[Dict]]:
    """
    Attempt to craft a CombinedItem.
    Returns: (success: bool, message: str, crafted_item: Optional[Dict])
    """
    # Check ingredients
    if not has_ingredients(player_inventory, combined_item.ingredients):
        return False, f"Missing ingredients for {combined_item.name}", None

    # Calculate success chance (tools + fire bonus if applicable)
    effective_has_tools = has_tools or has_fire
    success_chance = calculate_craft_success(player_expertise, combined_item.difficulty, effective_has_tools)

    # Roll
    if random.random() < success_chance:
        # Success: consume ingredients, add item
        consume_ingredients(player_inventory, combined_item.ingredients)
        crafted = {
            'name': combined_item.name,
            'category': combined_item.category.value,
            'description': combined_item.description,
            'quantity': 1
        }
        add_to_inventory(player_inventory, combined_item.name)
        return True, f"Successfully crafted {combined_item.name}!", crafted
    else:
        # Failure: partial waste (50% chance full loss, else partial)
        if random.random() < 0.5:
            consume_ingredients(player_inventory, combined_item.ingredients)
            msg = f"Failed to craft {combined_item.name} - materials wasted."
        else:
            msg = f"Failed to craft {combined_item.name} - partial materials lost."
        
        # Low chance of injury on critical fail
        if random.random() < INJURY_RISK_ON_FAIL * (1 - player_expertise/100):
            msg += " Minor injury sustained (-10 health)."
            # Future: apply health debuff to player
        
        return False, msg, None


def attempt_craft_super(
    player_inventory: List[Dict],
    player_expertise: float,
    super_item: SuperItem,
    has_tools: bool = False,
    has_advanced_tools: bool = False   # e.g., distiller, lab setup
) -> Tuple[bool, str, Optional[Dict]]:
    """
    Attempt to craft a SuperItem (more complex, higher rewards).
    Similar to combined, but with higher difficulty scaling and bonuses.
    """
    # Super items require more expertise threshold
    if player_expertise < 30:
        return False, f"Expertise too low ({player_expertise}%) for {super_item.name}", None

    if not has_ingredients(player_inventory, super_item.ingredients):
        return False, f"Missing ingredients for {super_item.name}", None

    # Super crafts get extra tool bonus
    effective_has_tools = has_tools or has_advanced_tools
    success_chance = calculate_craft_success(player_expertise, super_item.difficulty, effective_has_tools)
    success_chance += 0.10 if has_advanced_tools else 0  # +10% for lab/distiller

    if random.random() < success_chance:
        consume_ingredients(player_inventory, super_item.ingredients)
        crafted = {
            'name': super_item.name,
            'category': super_item.category.value,
            'effects': super_item.effects,
            'quantity': 1
        }
        add_to_inventory(player_inventory, super_item.name)
        return True, f"Masterfully crafted {super_item.name}! {list(super_item.effects.values())[0]}", crafted
    else:
        consume_ingredients(player_inventory, super_item.ingredients, {ing: 1 for ing in super_item.ingredients})
        msg = f"Failed to craft {super_item.name} - rare materials lost."
        if random.random() < INJURY_RISK_ON_FAIL * 1.5:  # Higher injury risk for advanced crafts
            msg += " Chemical burn or injury (-15 health)."
        return False, msg, None


def list_craftable_combined(player_inventory: List[Dict], expertise: float) -> List[Dict]:
    """
    Return list of combined items player can attempt (has ingredients).
    """
    craftable = []
    for item in COMBINED_ITEMS:
        if has_ingredients(player_inventory, item.ingredients):
            craftable.append({
                'name': item.name,
                'category': item.category.value,
                'difficulty': item.difficulty,
                'description': item.description
            })
    return craftable


def list_craftable_super(player_inventory: List[Dict], expertise: float) -> List[Dict]:
    """
    Return list of super items player can attempt (has ingredients + expertise threshold).
    """
    craftable = []
    for item in SUPER_ITEMS:
        if has_ingredients(player_inventory, item.ingredients) and expertise >= 30:
            craftable.append({
                'name': item.name,
                'category': item.category.value,
                'difficulty': item.difficulty,
                'effects': item.effects
            })
    return craftable


# =============================================================================
# Quick Test / Demo
# =============================================================================

if __name__ == "__main__":
    print("=== Crafting Logic Test ===\n")

    # Mock player inventory (add some ingredients)
    test_inventory = [
        {'name': 'Dried meat', 'quantity': 10},
        {'name': 'Animal fat', 'quantity': 5},
        {'name': 'Dried berries', 'quantity': 3},
        {'name': 'Fly Agaric', 'quantity': 2},
        {'name': 'Lion\'s Mane', 'quantity': 3},
        {'name': 'Reishi', 'quantity': 2},
    ]
    test_expertise = 85.0

    print("Craftable Combined Items:")
    print(list_craftable_combined(test_inventory, test_expertise))

    print("\nAttempting to craft Pemmican...")
    success, msg, result = attempt_craft_combined(
        test_inventory,
        test_expertise,
        next(i for i in COMBINED_ITEMS if i.name == "Pemmican"),
        has_tools=True,
        has_fire=True
    )
    print(f"Success: {success} | Message: {msg}")
    if result:
        print("Crafted:", result)

    print("\nRemaining inventory after craft:")
    print(test_inventory)

    print("\nCraftable Super Items:")
    print(list_craftable_super(test_inventory, test_expertise))