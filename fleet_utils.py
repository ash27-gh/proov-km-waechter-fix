# fleet_utils.py
# Utility helpers for Vossberg Mobility. Modernised 2026.

KM_PER_MILE = 1.60934          # 1 mile = 1.60934 km  →  divide km by this to get miles


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles."""
    return km / KM_PER_MILE


def format_number(value: float) -> str:
    """Format a float to one decimal place."""
    return f"{value:.1f}"
