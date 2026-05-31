# Gold Miner 🪙

A maze game built with Python's `turtle` library — guide the miner through the map, collect all 10 coins, and stay away from the monsters.

**BUCT · Team 1 · Final Project**  
Team leader: Hanjie Song &nbsp;|&nbsp; Xingyu Ren &nbsp;|&nbsp; Baiqi Zhao

---

## Characters

| Sprite | Role |
|--------|------|
| ![miner](person.gif) | **Miner** — the player you control |
| ![coin](coin.gif) | **Coin** — collect all 10 to win |
| ![monster](boss.gif) | **Monster** — touches you = game over |
| ![wall](wall.gif) | **Wall** — blocks movement |
| ![flag](red%20flag.gif) | **Red flag** — marks a coin you've already picked up |

---

## How to Play

1. Run the game:
   ```bash
   python3 小人吃金币.py
   ```
2. Use the **arrow keys** to move the miner.
3. Pick up all **10 coins** scattered across the maze.
4. **Avoid the 3 monsters** — they actively chase you.

---

## Win / Lose

| Result | Screen |
|--------|--------|
| ![win](level1.gif) | Collect all 10 coins → **Mission Complete** |
| ![lose](lose.gif) | Touch a monster → **Game Over** |

---

## How It Works

- The map is defined as a 2D list of characters (`W` = wall, `P` = player, `B` = monster, `C` = coin).
- The maze and coins are drawn using `t.stamp()`.
- The player is the default turtle; each monster is an independent `turtle.Turtle()` object.
- Monsters move every **300 ms** — 70 % of the time they chase the player, 30 % they wander randomly.
- `t.tracer(0)` + `t.update()` in a `while` loop keeps the screen fast and smooth.

---

## Key Functions Learned

| Function | Purpose |
|----------|---------|
| `t.register_shape()` | Load a `.gif` image as a turtle shape |
| `t.stamp()` | Print a copy of the current shape onto the canvas |
| `t.tracer(0)` | Disable auto-drawing for faster rendering |
| `t.ontimer()` | Schedule a callback after N milliseconds (used for monster movement) |
| `t.xcor() / t.ycor()` | Get the turtle's current coordinates |
| `t.listen() / t.onkey()` | Bind keyboard input to movement functions |

---

## Requirements

- Python 3.x  
- No extra packages needed — `turtle` is part of the standard library.
