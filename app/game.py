"""Simple day-by-day cookie shop simulation rules."""

import random
import math

STARTING_CASH = 100.0
TOTAL_DAYS = 30
COOKIE_VARIETIES = {
    "chocolate_chip": {
        "name": "Chocolate chip", "cost": 0.45, "price": 2.00,
        "emoji": "🍪", "description": "A neighborhood classic",
    },
    "snickerdoodle": {
        "name": "Snickerdoodle", "cost": 0.50, "price": 2.20,
        "emoji": "✨", "description": "Cinnamon sugar comfort",
    },
    "double_chocolate": {
        "name": "Double chocolate", "cost": 0.58, "price": 2.40,
        "emoji": "🍫", "description": "Extra rich and chocolatey",
    },
    "cookies_cream": {
        "name": "Cookies & cream", "cost": 0.64, "price": 2.60,
        "emoji": "🥛", "description": "Creamy with cookie bits",
    },
    "red_velvet": {
        "name": "Red velvet", "cost": 0.72, "price": 2.85,
        "emoji": "❤️", "description": "A fancy little favorite",
    },
}
DEFAULT_VARIETY = "chocolate_chip"
INGREDIENT_COST = COOKIE_VARIETIES[DEFAULT_VARIETY]["cost"]


def new_game():
    return {"day": 1, "cash": STARTING_CASH, "history": [], "last_report": None}


def play_day(game, bake_count, price, advertising, variety_id=DEFAULT_VARIETY):
    """Run a day and return an updated game state plus a day report."""
    variety = COOKIE_VARIETIES[variety_id]
    ingredient_cost = variety["cost"]
    bake_cost = bake_count * ingredient_cost

    # Higher prices soften demand; advertising and a small daily variation lift it.
    price_factor = max(0.18, 1.35 - price * 0.075)
    ad_boost = advertising * 0.72
    expected_demand = (12 + ad_boost) * price_factor
    demand = max(0, round(expected_demand + random.gauss(0, 2.2)))
    sold = min(bake_count, demand)
    customers = math.ceil(sold / 1.35) if sold else 0
    revenue = sold * price
    expenses = bake_cost + advertising
    profit = revenue - expenses
    remaining_cash = game["cash"] + profit

    report = {
        "day": game["day"], "baked": bake_count, "sold": sold,
        "customers": customers,
        "variety_id": variety_id, "variety_name": variety["name"],
        "ingredient_cost": ingredient_cost,
        "price": price, "advertising": advertising,
        "revenue": round(revenue, 2), "bake_cost": round(bake_cost, 2),
        "expenses": round(expenses, 2), "profit": round(profit, 2),
        "cash": round(remaining_cash, 2), "unsold": bake_count - sold,
    }
    updated = {
        "day": game["day"] + 1, "cash": round(remaining_cash, 2),
        "history": game["history"] + [report], "last_report": report,
    }
    return updated, report
