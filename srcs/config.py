import json
import sys
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from srcs.objects import Ghost, PacGum, Pacman, SuperPacGum

RED = "\033[91m"


class Config(BaseModel):
    """Load, validate, and expose game configuration values."""

    file_path: str = ""
    data: dict[str, Any] = {}
    time_limit: int = 0
    seed: int = 42
    lives: int = 3
    point_per_gum: int = 2
    point_per_sgum: int = 5
    point_per_ghost: int = 10
    highscore_file: str = 'highscores.json'
    default_values: list[str] = ["level_max_time", "seed", "lives",
                                 "points_per_pacgum",
                                 "points_per_super_pacgum",
                                 "points_per_ghost", "cheats"]

    @staticmethod
    def reject_duplicate_params(
        pairs: list[tuple[str, Any]],
    ) -> dict[str, Any]:
        """Build a JSON object mapping while rejecting duplicate keys.

        Args:
            pairs: Key-value pairs parsed from a JSON object.

        Returns:
            Mapping constructed from the supplied pairs.

        Raises:
            ValueError: If a key occurs more than once.
        """
        params: dict[str, Any] = {}
        for key, value in pairs:
            if key in params:
                raise ValueError(f"Duplicate parameter: {key}")
            params[key] = value
        return params

    @staticmethod
    def check_values(value: Any, path: str = "config") -> None:
        """Reject negative numeric values recursively in JSON data.

        Args:
            value: JSON value to validate.
            path: Human-readable location used in validation errors.

        Raises:
            ValueError: If a numeric value is negative.
        """
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            if value < 0:
                raise ValueError(f"{path} cannot be negative")
        elif isinstance(value, dict):
            for key, item in value.items():
                Config.check_values(item, f"{path}.{key}")
        elif isinstance(value, list):
            for index, item in enumerate(value):
                Config.check_values(item, f"{path}[{index}]")

    def parse(self, content: str) -> dict[str, Any]:
        """Parse JSON text and reject duplicate keys and negative values.

        Args:
            content: JSON text to parse.

        Returns:
            Parsed and validated configuration data.

        Raises:
            json.JSONDecodeError: If the JSON text is malformed.
            ValueError: If duplicate keys or negative values are found.
        """
        data: dict[str, Any] = json.loads(
            content, object_pairs_hook=self.reject_duplicate_params
        )
        self.check_values(data)
        return data

    def extract(self) -> None:
        """Read the configured file and apply supported default values."""
        try:
            with open(self.file_path, "r") as f:
                content = "".join(line.split("#", 1)[0] + "\n" for line in f)
            self.data = self.parse(content)
        except FileNotFoundError as e:
            print(f"{RED}Error: File not found - {e}", file=sys.stderr)
            sys.exit(1)
        except OSError as e:
            print(f"{RED}Error: Cannot read file - {e}", file=sys.stderr)
            sys.exit(1)
        except ValueError as e:
            print(f"{RED}Error: Invalid JSON format - {e}", file=sys.stderr)
            sys.exit(1)
        for key in self.default_values:
            if key not in self.data:
                print(f"{RED}Warning: Missing '{key}' ", end="",
                      file=sys.stderr)
                print(f"{RED}in config, using default value.", file=sys.stderr)

        self.time_limit = self.data.get("level_max_time", 90)
        self.seed = self.data.get("seed", 42)
        self.lives = self.data.get("lives", 3)
        self.point_per_gum = self.data.get("points_per_pacgum", 1)
        self.point_per_sgum = self.data.get("points_per_super_pacgum", 3)
        self.point_per_ghost = self.data.get("points_per_ghost", 6)
        self.highscore_file = self.data.get(
            "highscore_filename", 'highscores.json')


class GameState(BaseModel):
    """Store the live entities and mutable results of the active game."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    pacman: Pacman | None = None
    score: int = 0
    lives: int = 3
    frightened_timer: float = 0.0
    frozen_timer: float = 0.0
    ghosts: list[Ghost] = Field(default_factory=list)
    pacgums: list[PacGum] = Field(default_factory=list)
    super_pacgums: list[SuperPacGum] = Field(default_factory=list)


class GameResults():
    """Share final score and level data with end-of-game screens."""

    _instance: 'GameResults | None' = None

    @classmethod
    def _getinstance(cls) -> 'GameResults':
        """Return the initialized singleton.

        Returns:
            The initialized shared game results instance.

        Raises:
            RuntimeError: If no game results instance has been initialized.
        """
        if cls._instance is None:
            raise RuntimeError("Game results have not been initialized")
        return cls._instance

    def __new__(cls, *args: Any, **kwargs: Any) -> 'GameResults':
        """Create and retain the single shared results instance.

        Args:
            *args: Positional arguments accepted by the constructor.
            **kwargs: Keyword arguments accepted by the constructor.

        Returns:
            The shared game results instance.
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(
        self, score: int, level: int, file: str = 'highscores.json'
    ) -> None:
        """Store the final score, completed level, and high-score path.

        Args:
            score: Final player score.
            level: Highest or completed level.
            file: Path to the high-score records file.
        """
        self.score = score
        self.level = level
        self.file = file
