import math
import random
from server.config import EXPERTISE_K_FACTOR  # Example import

def calculate_global_expertise(hours_survived: float, phase: int = 1) -> float:
    k = EXPERTISE_K_FACTOR  # Adjust per phase from config/docs
    return min(300.0, math.sqrt(hours_survived) * k * 10)  # Cap example

def simulate_player_lifespan(phase: int = 1) -> Dict:
    # (Full sim from docs—truncated for brevity)
    hours = 0
    expertise = 0.0
    while True:
        hours += 1
        expertise = calculate_global_expertise(hours, phase)
        risk = 0.0008 - (0.00005 * expertise)
        if random.random() < max(0, risk):
            break
    return {'hours_survived': hours, 'final_expertise': expertise}

# Gap: Add Monte Carlo; integrate phase-specific K factors.