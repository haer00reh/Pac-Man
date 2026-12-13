# Task Distribution

This project was developed collaboratively by **haer-reh** and **amerkht**.
The responsibilities below reflect the backend/frontend separation described in
the README.

## haer-reh: Backend and Game Engine

| Area | Responsibilities | Key files |
|---|---|---|
| Game engine | Implement maze and entity initialization, movement, collisions, score, lives, timer, levels, and game status | `srcs/game.py` |
| Configuration | Parse and validate JSON configuration, apply defaults, and manage shared game results | `srcs/config.py` |
| Game objects | Define Pac-Man, Pac-Gum, Super Pac-Gum, ghost, and game-state models | `srcs/objects.py` |
| Ghost AI | Implement targeting and movement behavior for Blinky, Pinky, Inky, and Clyde | `srcs/ghosts.py` |
| Maze integration | Connect maze generation and level dimensions with the game engine | `srcs/game.py`, `config.json` |
| Backend testing | Debug game logic, movement, collisions, scoring, cheats, mypy, and flake8 issues | `srcs/game.py`, `srcs/config.py`, `srcs/objects.py`, `srcs/ghosts.py` |

## amerkht: Frontend and Pygame Interface

| Area | Responsibilities | Key files |
|---|---|---|
| Application controller | Initialize Pygame, run the main loop, process events, and switch screens | `pac-man.py`, `srcs/gui.py` |
| Screens | Implement the menu, game, leaderboard, game-over, and win interfaces | `srcs/screens/` |
| Rendering | Convert engine state and maze coordinates into Pygame graphics | `srcs/drawer.py` |
| Input handling | Convert keyboard and button events into directions and screen actions | `srcs/screens/gameScreen.py`, `srcs/screens/menuScreen.py`, `srcs/button.py` |
| UI feedback | Display score, timer, level, lives, ghosts, Pac-Gums, and Pac-Man | `srcs/drawer.py`, `srcs/screens/gameScreen.py` |
| Results interface | Collect player names and display saved leaderboard records | `srcs/screens/gameoverScreen.py`, `srcs/screens/wonscreen.py`, `srcs/screens/leaderboardScreen.py` |

## Shared Responsibilities

- Integrate the Pygame frontend with the `Game` engine.
- Test Pac-Man movement, ghost behavior, collisions, level transitions, score
  tracking, and life management.
- Verify that configuration values and JSON high scores work correctly.
- Review and improve code readability and maintainability.
- Refine the README and project-management documentation.
- Review AI-assisted suggestions before including them in the project.

## Work Summary

| Contributor | Primary contribution |
|---|---|
| haer-reh | Game engine, configuration, game-state models, ghost AI, and backend debugging |
| amerkht | Pygame application flow, screens, input, rendering, animations, and score interfaces |
| Both | Integration, testing, documentation review, and final project validation |