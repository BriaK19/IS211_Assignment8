# IS211_Assignment8 – Pig Game with Factory & Proxy Patterns

**Course:** IS 211 / Week 8 
**Student:** Bria King

## Overview
This project extends a Pig dice game with two design patterns:
- **Factory Pattern:** `PlayerFactory` creates `Player` (human) or `ComputerPlayer` (AI) based on CLI args.
- **Proxy Pattern:** `TimedGameProxy` wraps `Game` to add a 1-minute time limit without changing core logic.

## How to Run
```bash
# Human vs Computer
python pig_game.py --player1 human --player2 computer

# Computer vs Computer
python pig_game.py --player1 computer --player2 computer

# Timed mode (1-minute limit)
python pig_game.py --player1 computer --player2 computer --timed


	
