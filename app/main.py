"""Web entry point for Lana's Cookie Shop."""

import os
import sys
import math

from flask import Flask, redirect, render_template, request, session, url_for

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app.game import INGREDIENT_COST, TOTAL_DAYS, new_game, play_day

app = Flask(__name__, template_folder="../templates", static_folder="../static")
app.secret_key = os.environ.get("COOKIE_SHOP_SECRET", "lana-cookie-shop-local-dev-key")


@app.route("/", methods=["GET", "POST"])
def shop():
    if "game" not in session:
        session["game"] = new_game()
    game = session["game"]
    # Older browser sessions may have a report from before customers were added.
    if game.get("last_report") and "customers" not in game["last_report"]:
        for report in game["history"]:
            report["customers"] = math.ceil(report["sold"] / 1.35) if report["sold"] else 0
        game["last_report"]["customers"] = math.ceil(game["last_report"]["sold"] / 1.35) if game["last_report"]["sold"] else 0
        session["game"] = game
    error = None

    if request.method == "POST":
        action = request.form.get("action", "day")
        if action == "restart":
            session["game"] = new_game()
            return redirect(url_for("shop"))
        if game["day"] > TOTAL_DAYS:
            return redirect(url_for("shop"))
        try:
            bake_count = int(request.form.get("bake_count", "0"))
            price = round(float(request.form.get("price", "0")), 2)
            advertising = round(float(request.form.get("advertising", "0")), 2)
            if not 0 <= bake_count <= 500:
                raise ValueError("Choose between 0 and 500 cookies to bake.")
            if not 0.25 <= price <= 20:
                raise ValueError("Set a cookie price between $0.25 and $20.00.")
            if not 0 <= advertising <= 500:
                raise ValueError("Advertising must be between $0 and $500.")
            if bake_count * INGREDIENT_COST + advertising > game["cash"]:
                raise ValueError("That plan costs more than your available cash.")
            game, _ = play_day(game, bake_count, price, advertising)
            session["game"] = game
            return redirect(url_for("shop"))
        except (ValueError, TypeError) as exc:
            error = str(exc) or "Please enter valid numbers."

    return render_template(
        "index.html", game=game, error=error, total_days=TOTAL_DAYS,
        ingredient_cost=INGREDIENT_COST,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5001")), debug=False)
