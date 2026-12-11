This project was created as part of the 42 curriculum by **haer-reh** and **amerkht**.

## Description

This project recreates the classic Pac-Man experience, bringing the iconic maze-chasing gameplay to life.

Navigate through mazes, collect Pac-Gums, avoid ghosts, and aim for the highest score. The game features multiple levels, ghost AI, collision detection, and score tracking and a cheat mode for testing purposes.


## Installation & Execution

Clone the repository and navigate to the project directory.

Install the required dependencies and launch the game:

```bash
make install
make run
```

## Resources

- [Pygame Documentation](https://www.pygame.org/docs/)

## AI Usage

AI tools were used as development assistants for:
- Identifying and resolving `mypy` and `flake8` errors.
- Improving code readability and maintainability.
- Refining the documentation and README structure.

All project implementation and development decisions were reviewed by the authors.

## Software Architecture and Implementation

The project follows a simple backend/frontend-style separation. Pygame and the
screen classes form the frontend, while `game.py` acts as the backend game
engine. The two sides communicate through the `GameState` object: the frontend sends
input and time to the engine, and the engine exposes the updated state for the
frontend to render.

## `game.py`: the game engine by haer-reh

### game.py owns the rules and state that define the game. Its `Game` class:

- loads and validates the active configuration;
- generates and stores each maze;
- creates Pac-Man, Pac-Gums, Super Pac-Gums, and ghosts;
- converts keyboard input into a requested direction;
- advances movement according to elapsed time;
- checks Pac-Gum, Super Pac-Gum, ghost, life, timer, and level collisions;
- updates score, lives, frightened-ghost state, levels, and final status;
- exposes the resulting state through `self.state`, `self.maze`, and the
  related engine fields.

The engine update pipeline is centered in `Game.update(delta_time)`. The frontend
does not calculate movement or collision outcomes itself: `GameScreen` passes
Pygame input and frame time to `Game`, and `Game` performs the simulation.

## `objects.py` provides the Pydantic data models used by the engine,
including `Pacman`, `PacGum`, `SuperPacGum`, `Ghost`, and `GameState`.

## `ghosts.py` specializes the ghost targeting rules for Blinky, Pinky, Inky, and Clyde. 
The engine calls these ghosts movement and targeting methods,
so AI behavior remains separate from Pygame rendering.

## `config.py`: configuration and shared results

`srcs/config.py` supplies the configuration data model and the JSON parsing
logic. `Config.extract()` reads the selected JSON file, removes comments,
rejects duplicate parameters and negative values, applies defaults, and stores
parsed settings such as lives, seed, time limit, and points.

The interaction starts in `Game.setup()`:

1. `Game.setup()` gives the JSON path to `Config`.
2. `Config.extract()` parses the file and populates `Config.data` and the
   typed convenience fields.
3. `Game.load_level()` uses the seed and level dimensions to generate a maze.
4. `Game.init_positions()` uses the configured lives, Pac-Gum count, and score
   values to initialize the entities.
5. `Game.update()` applies the configured cheats and level rules during play.

`Config` also supplies the high-score file used by `GameResults`, while
`GameResults` acts as a small shared result store between the game and result
screens. When play ends, `GameScreen` creates a result containing the score and
level. `GameOverScreen` or `WonScreen` reads that result and saves the player's
name and score to JSON. `LeaderboardScreen` reads the same file and displays the
top records.



.
---
## rendering and input: the frontend by amerkht

The frontend files are primarily presentation and input adapters:

- `srcs/screens/gameScreen.py` creates `Game`, forwards keyboard directions,
  calls `game.update(dt)`, and switches to the win or game-over screen.
- `srcs/drawer.py` reads the engine state and converts maze coordinates into
  Pygame positions. It draws the maze, Pac-Man, ghosts, and Pac-Gums.
- `srcs/screens/menuScreen.py` renders and handles menu choices.
- `srcs/screens/leaderboardScreen.py` loads and displays saved high scores.
- `srcs/screens/gameoverScreen.py` and `srcs/screens/wonscreen.py` collect the
  player name and persist final results.
- `srcs/button.py` provides reusable Pygame button interactions.

This division keeps simulation-independent data and rules in `game.py`,
configuration concerns in `config.py`, reusable game entities in
`srcs/objects.py`, AI targeting in `srcs/ghosts.py`, and Pygame presentation in
the screen and drawing modules.

## Maze Generation
mazegenerator-2.1.0-py3-none-any.whl is a third-party package used to generate random mazes. It is installed via `make install` and imported in `game.py`. The maze generator uses a seeded random number generator to produce deterministic mazes based on the configuration's `seed` parameter. Each level's dimensions are specified in the configuration file, and the maze generator ensures that the generated maze is valid and playable.

## Configuration
| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `lives` | `int` | `3` | Starting number of player lives. |
| `level_max_time` | `int` | `90` | Time limit per level (in seconds). |
| `points_per_pacgum` | `int` | `2` | Points awarded per standard Pac-Gum collected. |
| `points_per_superpacgum` | `int` | `5` | Points awarded per Super Pac-Gum collected. |
| `points_per_ghost` | `int` | `10` | Points awarded per ghost eaten. |
| `pacgum` | `int` | `0` | Number of Pac-Gums spawned per level. |
| `seed` | `int` | `42` | RNG seed for deterministic map generation. |
| `cheat_mode` | `bool` | `false` | Enables debug/cheat features when `true`. |
| `highscore_file` | `string` | `"highscores.json"` | File path used to save and load high scores. |
| `levels` | `list[dict]` | `[]` *(Exits)* | List of level dimensions (`width`, `height`). **Required** — the game exits if omitted or empty. |

### Example (`configs/default.json`)

```json
{
  "lives": 3,
  "level_max_time": 90,
  "points_per_pacgum": 2,
  "points_per_superpacgum": 5,
  "points_per_ghost": 10,
  "pacgum": 50,
  "seed": 42,
  "cheat_mode": false,
  "highscore_file": "highscores.json",
  "levels": [
    { "width": 15, "height": 15 },
    { "width": 20, "height": 20 }
  ]
}
```
> **Note:** Any omitted optional parameter automatically falls back to its default value. Make sure `levels` contains at least one valid `{ "width": N, "height": N }` entry so the game does not quit immediately on launch.

## Project Management


The project was developed collaboratively by two students.

We divided responsibilities according to different components
of the game, allowing us to work independently while maintaining
communication and coordinating integration.

We used Git for version control, with separate branches for
development and a shared main branch for stable versions.

For more details about task distribution, planning, and project
organization, see the [Project Management](./project_management/)
directory.