# Fishing Quest

A text-based fishing game for the terminal, written in Python. Catch fish, sell them, and buy better gear.

## Features

- 30 kinds of fish, from anchovy to megalodon, with weighted rarity
- Rarer fish sell for more
- A shop with three upgrades that can be combined
- A cooldown between casts
- Progress saved automatically to `data.json`

## Requirements

Python 3. No extra packages needed.

## How to run

```sh
python fishingtui.py
```

## Menu

| Option | Action |
|---|---|
| 1 | Fish |
| 2 | Shop (type the item name exactly as shown) |
| 3 | Show inventory |
| 4 | Sell fish or items (type the name exactly as shown) |
| 5 | Check balance |

To quit, press `Ctrl+C` at the main menu.

## Shop

| Item | Price | Effect |
|---|---|---|
| Quick-Cast Rod | $15,000 | Cooldown drops from 3 seconds to 1.5 |
| Lucky Lure | $35,000 | Better odds for rare fish |
| Multi-Hook Rod | $70,000 | 3 fish per cast (repeats possible) |

Items can be sold back for their full price.

## Prices

Each fish sells for `5000 / weight`, rounded. A lower weight means a rarer and more valuable fish.

## Python concepts and libraries used

Lists, tuples and dictionaries, weighted random choices, loops, functions, `global`, error handling, timers, and saving data with JSON.
