from srcs.screens.screen import Screen, Screens, Font
import pygame as py
from typing import List, Dict
from srcs.game import Game
import sys
import json
from srcs.error import Error


class LeaderboardScreen(Screen):
    """Display the leaderboard and handle navigation back to the main menu."""

    def __init__(self, w: int, h: int) -> None:
        """Initialize the leaderboard screen.

        Sets up the background, screen dimensions, leaderboard data, and
        navigation message. Loads the leaderboard records from the configured
        file.
        """
        self.next_screen: Screens = Screens.NONE
        self.width: int
        self.height: int
        self.width, self.height = py.display.get_window_size()
        self.caption_text: str = "Leaderboard Screen"
        img: py.Surface = py.image.load('assets/leaderboard_bg.jpeg')
        self.bg = py.transform.scale(img, (self.width, self.height))
        self.quit = False
        self.leaderboard: List[Dict[str, str | int]] = []
        self.file_not_found: bool = True
        self.message_event = Font.CUSTOM(size=15).render(
            f"Press {'space'.upper()} to return to the menu",
            True,
            "yellow"
        )
        self.message_rect = self.message_event.get_rect(
            center=(self.width // 2, 200))
        self.upload()

    def upload(self) -> None:
        """Load and sort leaderboard records from the configured JSON file.

        Retrieves the configuration path, loads the records, limits the results
        to the top ten entries, and sorts them by score in descending order.
        Updates the file_not_found attribute based on file availability.

        Returns:
            None

        Raises:
            Error: If an exception occurs while reading or parsing the records
            file,
                except when the file does not exist.
        """
        config: str = Game._getconfig(sys.argv[1] if len(sys.argv) >= 2
                                      else None)
        data: list = []
        try:
            with open(config, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except FileNotFoundError:
            return
        except Exception as e:
            raise Error(e)
        else:
            self.file_not_found = False
        data = data[:10]
        data.sort(key=lambda e: e.get('score'), reverse=True)
        self.leaderboard = data

    def draw(self, screen: py.Surface) -> None:
        """Render the leaderboard screen.

        Displays the leaderboard records when available, or an empty-state
        message when no records file is found. Also renders the navigation
        instruction.

        Args:
            screen: Pygame surface on which the leaderboard is rendered.

        Returns:
            None
        """
        py.display.set_caption(self.caption_text)
        screen.blit(self.bg, (0, 0))
        if not self.file_not_found:
            for i, ele in enumerate(self.leaderboard):
                screen.blit(*self.format_record(ele, i))
        else:
            text: py.Surface = Font.CUSTOM(size=20).render(
                    "- empty -".upper(), True, 'white'
                )
            rect = text.get_rect(center=(self.width//2, self.height // 2))
            screen.blit(
                text, rect
            )
        screen.blit(self.message_event, self.message_rect)

    def format_record(
        self, ele: Dict[str, str | int], i: int
    ) -> tuple[py.Surface, py.Rect]:
        """Format a leaderboard entry for display.

        Creates a text surface containing the player's rank, name, and score,
        and calculates its position on the screen.

        Args:
            ele: Dictionary containing the player's leaderboard record.
            i: Zero-based index of the record in the leaderboard.

        Returns:
            A tuple containing the rendered text surface and its position
            rectangle.
        """
        text = Font.CUSTOM(size=20).render(
            f"{i + 1}.{str(ele.get('name', None))} - {ele.get('score')} pts",
            False,
            'white'
        )
        text_rect = text.get_rect()
        text_rect.center = (self.width // 2,
                            ((self.height // 2) - 100) + i * 50)
        return text, text_rect

    def update(self, dt: float, surface: py.Surface) -> None:
        """Update the leaderboard screen state.

        This screen does not require continuous state updates.

        Args:
            dt: Time elapsed since the previous frame, in seconds.
            surface: Pygame surface associated with the current screen.

        Returns:
            None
        """
        pass

    def event_handler(self, events: List[py.event.Event]) -> None:
        """Handle keyboard events on the leaderboard screen.

        Listens for the Space key to return to the main menu.

        Args:
            events: List of Pygame events to process.

        Returns:
            None
        """
        for e in events:
            if e.type == py.KEYDOWN:
                if e.key == py.K_SPACE:
                    self.next_screen = Screens.MENUSCREEN
