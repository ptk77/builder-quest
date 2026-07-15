"""Points and XP system for Builder Quest."""

from data.mock_data import TIERS


def get_tier(xp: int) -> dict:
    """Get the current tier based on XP."""
    current_tier = TIERS[0]
    for tier in TIERS:
        if xp >= tier["min_xp"]:
            current_tier = tier
    return current_tier


def get_next_tier(xp: int) -> dict | None:
    """Get the next tier to unlock."""
    for tier in TIERS:
        if xp < tier["min_xp"]:
            return tier
    return None


def xp_to_next_tier(xp: int) -> int:
    """Calculate XP remaining to reach the next tier."""
    next_tier = get_next_tier(xp)
    if next_tier is None:
        return 0
    return next_tier["min_xp"] - xp


def progress_to_next_tier(xp: int) -> float:
    """Calculate progress percentage toward the next tier (0.0 to 1.0)."""
    current = get_tier(xp)
    next_t = get_next_tier(xp)
    if next_t is None:
        return 1.0
    range_total = next_t["min_xp"] - current["min_xp"]
    progress = xp - current["min_xp"]
    return progress / range_total if range_total > 0 else 1.0
