from server.models.alliance import Alliance

def create_alliance(actual_members: int = 5) -> Alliance:
    return Alliance(actual_members=actual_members)

def simulate_alliance_growth(alliance: Alliance, days: int):
    for _ in range(days):
        alliance.advance_day()
    return alliance.status_report()

# Example usage in tests or API
if __name__ == "__main__":
    a = create_alliance(5)
    a.trigger_freeloader_label(2)
    print(simulate_alliance_growth(a, 10))
    
    # ... (existing code from alliances.py)

def apply_freeloader_penalties(alliance: Alliance, player_scores: Scores):
    """Instant denial if freeloader (during probation)."""
    if player_scores.is_freeloader:
        # Revoke access (e.g., flag)
        print("Instant denial: No alliance resources/research")
        return {"access": False}
    return {"access": True}

# Update test block
if __name__ == "__main__":
    # ... (existing)
    print("\nFreeloader Test:")
    test_scores = Scores(activity=20, contribution=25)  # Below threshold
    print(apply_freeloader_penalties(a, test_scores))
