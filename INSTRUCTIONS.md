# PAC-MAN

## Launching the Game
- **Packaged version:** Run `launcher.sh` from the package directory.
- **Development version:** Run `make run` from the project repository root.

## Controls

**Movement**
- ↑ Up Arrow: Move North
- ↓ Down Arrow: Move South
- ← Left Arrow: Move West
- → Right Arrow: Move East

**Cheats/DEBUG**
- N: Skip to the next level
- B: Go back to the previous level
- I: Toggle invincibility
- F: Toggle ghost freezing
- S: Toggle frightened mode

## Options
Available game options can be accessed from the main menu.

## Configuration
The `config.json` file contains the game's configuration settings.

You can edit this file to customize the game. Keep the JSON format valid when making changes, comments are allowed though.

## High Scores
After winning or losing, enter a name containing up to ten letters, numbers,
or spaces and press Enter to save the result. The leaderboard ranks the ten
highest scores by score and stores results in the local JSON file selected by
`highscore_filename` in `config.json` (default: `highscores.json`). Saved scores
persist between game sessions.

Enjoy the game!