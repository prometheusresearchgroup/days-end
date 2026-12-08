"""
Days End - Phase One Animals, Fowl, and Fish Item List Script
This script catalogs animals, fowl, and fish as in-game items with realistic properties.
Each item is structured for easy integration into game systems (e.g., hunting, fishing, raising, utility crafting).
Properties include nutritional (meat/organs/fat), medicinal, utility (bones for broth/tools/weapons, organs/fat for food, fur/leather for clothing/protection, sinew for threads), and manner of trap/catch/kill.

Structure:
- AnimalItem class: Multi-property with hunting/fishing/raising difficulty and methods.
- Global lists: ANIMALS (mammals), FOWL (birds), FISH.
- Helper functions: Filter by habitat/method, simulate hunting/fishing/raising yield (random based on difficulty/expertise).

Data is realistic, global, and tied to survival mechanics (e.g., calories for bunker consumption, materials for crafting).
Habitats: Forest, Plains, River/Lake, Urban/Ruins, Coastal, Arctic (global proxy).
Difficulty: 1-5 (1=easy hunt/raise, 5=hard).
Methods: Trap (snares/pits), Catch (nets/hooks), Kill (primitive: spears/arrows; advanced later).
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

class PropertyType(Enum):
    NUTRITIONAL_MEAT = "nutritional_meat"
    NUTRITIONAL_ORGANS = "nutritional_organs"
    NUTRITIONAL_FAT = "nutritional_fat"
    MEDICINAL = "medicinal"
    UTILITY_BONES = "utility_bones"  # Broth, tools/weapons
    UTILITY_ORGANS_FAT = "utility_organs_fat"  # Food
    UTILITY_FUR_LEATHER = "utility_fur_leather"  # Clothing/protection
    UTILITY_SINEW = "utility_sinew"  # Threads
    POISONOUS_TO_ALIENS = "poisonous_to_aliens"  # Optional for organs/fat

class Habitat(Enum):
    FOREST = "forest"
    PLAINS = "plains