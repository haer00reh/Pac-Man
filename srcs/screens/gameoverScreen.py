from srcs.screens.screen import Screen, Screens, Font
import pygame as py
from srcs.config import GameResults
from typing import Tuple, List, Dict
import json
from json import JSONDecodeError
from pathlib import Path
from srcs.error import Error


class GameOverScreen(Screen):
    """Represent the game-over screen and handle player score submission."""
    def __init__(self) -> None:
        """
        Initialize the game-over screen.

        Sets up the background, input box, game results, and screen state.
        """
        self.next_screen: Screens = Screens.NONE
        self.width: int
        self.height: int
        self.width, self.height = py.display.get_window_size()
        self.caption_text: str = "Game Screen"
        game_over_img: py.Surface = py.image.load(
            "assets/game_over_bg.jpeg").convert()
        self.background: py.Surface = py.transform.scale(
            game_over_img, (self.width, self.height))
        self.results: GameResults = GameResults._getinstance()
        box_width = 610
        box_height = 80
        self.text_box_rect: py.Rect = py.Rect(
            (self.width // 2) - (box_width // 2),
            (self.height // 2) - (box_height // 2) + 250,
            box_width, box_height
        )
        self.box_color: py.Color = py.Color("#373A3DFF")
        self.input_text: str = ''
        self.quit: bool = False
        py.display.set_caption(self.caption_text)

    def draw(self, screen: py.Surface) -> None:
        """Render the game-over screen.

        Args:
            screen: Pygame surface on which the screen is drawn.

        Returns:
            None
        """
        screen.blit(self.background, (0, 0))
        py.draw.rect(
            screen, self.box_color, self.text_box_rect, border_radius=6)

        text_surface: py.Surface = Font.CUSTOM(size=60).render(
            self.input_text, True, 'white')

        text_rect: py.Rect = text_surface.get_rect()
        text_rect.center = self.text_box_rect.center
        screen.blit(text_surface, text_rect)
        screen.blit(*self.get_message())
        screen.blit(*self.get_info())

    def update(self, dt: float, surface: py.Surface) -> None:
        """Update the game-over screen state.

        Args:
            dt: Time elapsed since the previous frame, in seconds.
            surface: Pygame surface associated with the current screen.

        Returns:
            None
        """
        pass

    def event_handler(self, events: List[py.event.Event]) -> None:
        """Handle keyboard events for player name input and score submission.

        Processes character input, backspace, and Enter key events. Submits the
        score when the player enters a non-empty name.

        Args:
            events: List of Pygame events to process.

        Returns:
            None
        """
        for e in events:
            if e.type == py.KEYDOWN:
                if e.key == py.K_RETURN:
                    if len(self.input_text) != 0:
                        self.save_record()
                        self.next_screen = Screens.LEADERBOARDSCREEN
                if e.key == py.K_BACKSPACE:
                    self.input_text = self.input_text[:-1]
                elif len(self.input_text) >= 10:
                    continue
                else:
                    self.input_text += (e.unicode
                                        if self.valid_name(e.unicode)
                                        else '')

    def valid_name(self, s: str) -> bool:
        """Check whether a character is valid for a player name.

        Accepts alphanumeric characters and spaces.

        Args:
            s: Character to validate.

        Returns:
            True if the character is alphanumeric or a space, otherwise False.
        """
        if s in ' ':
            return True
        if not s.isalnum():
            return False
        return True

    def get_info(self) -> Tuple[py.Surface, py.Rect]:
        """Render the player's score and current level.

        Returns:
            A tuple containing the rendered text surface and its position
            rectangle.
        """
        text: py.Surface = Font.CUSTOM(size=20).render(
            (f"score: {self.results.score}    "
             f"level: {self.results.level}").upper(),
            True,
            'white'
        )
        text_rect: py.Rect = text.get_rect(
            center=(self.width // 2,
                    (self.height) - 100
                    ))
        return text, text_rect

    def save_record(self) -> None:
        """Save the player's score and level to the records file.

        Creates the records file if it does not exist; otherwise, appends the
        new record while preserving the existing records.
        """
        file: Path = Path(self.results.file)
        self.input_text = self.input_text.strip()
        if not file.exists():
            self.write(file)
        else:
            self.append(file)

    def write(self, f: Path) -> None:
        """Create the records file with the player's current result.

        Writes the player's name, score, and level as a JSON list.

        Args:
            f: Path to the records file.

        Returns:
            None

        Raises:
            Error: If an exception occurs while writing the records file.
        """
        try:
            with open(f.__str__(), 'w', encoding='utf-8') as fd:
                data = []
                data.append({
                    "name": self.input_text,
                    "score": self.results.score,
                    'level': self.results.level
                })
                json.dump(data[:10], fd, indent=4)
        except Exception as e:
            raise Error(e)

    def append(self, f: Path) -> None:
        """Append the player's result to the existing records file.

        Loads existing records, sorts them by score in descending order,
        and retains the highest-scoring entries before adding the new record.
        If the JSON file is invalid, recreates it using the current result.

        Args:
            f: Path to the records file.

        Returns:
            None

        Raises:
            Error: If an exception occurs while reading or writing the records
            file.
        """
        try:
            with open(f.__str__(), 'r', encoding='utf-8') as fd:
                data: List[Dict[str, str | int]] = json.load(fd)
            data.sort(key=lambda e: e['score'], reverse=True)
            data = data[:9]
            with open(f.__str__(), 'w', encoding='utf-8') as fd:
                data.append({
                    "name": self.input_text,
                    "score": self.results.score,
                    "level": self.results.level
                })
                data.sort(key=lambda e: e['score'], reverse=True)
                json.dump(data, fd, indent=4)

        except JSONDecodeError:
            self.write(f)
        except Exception as e:
            raise Error(e)

    def get_message(self) -> Tuple[py.Surface, py.Rect]:
        """Render the instruction message displayed on the game-over screen.

        Returns:
            A tuple containing the rendered message surface and its position
            rectangle.
        """
        text: py.Surface = Font.CUSTOM(size=20).render(
            "enter your name and press enter to save score".upper(),
            True,
            'white'
        )
        text_rect: py.Rect = text.get_rect(
            center=(self.width // 2,
                    (self.height // 2) + 150
                    ))
        return text, text_rect
