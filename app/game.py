"""Simple day-by-day cookie shop simulation rules."""

import random
import math

STARTING_CASH = 100.0
TOTAL_DAYS = 30
INGREDIENT_COST = 0.45


def new_game():
    return {"day": 1, "cash": STARTING_CASH, "history": [], "last_report": None}


def play_day(game, bake_count, price, advertising):
    """Run a day and return an updated game state plus a day report."""
    bake_cost = bake_count * INGREDIENT_COST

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
