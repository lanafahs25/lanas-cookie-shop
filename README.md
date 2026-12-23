# Lana's Cookie Shop

## Why I made this

The sole purpose of this project is for me to learn Codex and how it works alongside its skills. I only did QA and prompted Codex so features could be added and changed. Codex generated and updated the project in response to those prompts.

A small browser game built with Flask, HTML, and CSS. Run a cookie shop for 30 days: choose how many cookies to bake, set a price, and decide how much to spend on advertising. Each day shows animated customers arriving to buy cookies, plus sales, revenue, expenses, profit, and cash in the till.

## Run locally

1. Make sure Python 3 is installed.
2. In this folder, run `sh run.sh`.
3. Open [http://127.0.0.1:5001](http://127.0.0.1:5001) in your browser.

The first run creates a local `.venv` and installs Flask. Stop the server with `Ctrl+C`.

## Project layout

```text
app/                 Flask routes and game rules
templates/index.html Page markup
static/css/style.css Page styling
static/js/varieties.js Flavor selection behavior
requirements.txt     Python dependencies
run.sh               Local setup and launch
```

The game begins with $100. Choose from chocolate chip, snickerdoodle, double chocolate, cookies & cream, or red velvet. Each flavor has its own ingredient cost and suggested menu price, which you can adjust. Sales depend on price and advertising, with a small random daily variation. Game progress is stored in the browser session.
