import random

trails = [
    {"name": "Crystal Bridges Trail", "distance_km": 5.0, "shade": "mostly shaded"},
    {"name": "Slaughter Pen Trail", "distance_km": 7.5, "shade": "partially shaded"},
    {"name": "Coler Mountain Preserve Loop", "distance_km": 6.0, "shade": "open + forest mix"},
    {"name": "North Bentonville Trail", "distance_km": 4.0, "shade": "mostly open"},
    {"name": "Blowing Springs Loop", "distance_km": 8.0, "shade": "heavily shaded"}
]

def suggest_trail(user_distance):
    # simple match: within ±2 km of preference
    matches = [t for t in trails if abs(t["distance_km"] - user_distance) <= 2]
    if matches:
        return random.choice(matches)
    return random.choice(trails)
