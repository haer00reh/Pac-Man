import pygame as py
from srcs.screens.menuScreen import MenuScreen
from srcs.screens.screen import Screens
from srcs.screens.gameoverScreen import GameOverScreen
from srcs.screens.gameScreen import GameScreen
from srcs.screens.leaderboardScreen import LeaderboardScreen
from srcs.screens.wonscreen import WonScreen
from srcs.screens.instructionScreen import InstructionScreen
from typing import Any
from srcs.event_handler import poll_events, InputState, KEY_TO_ACTION
import time


class GUI:
    """Manage the Pygame application window and main event loop.

    Handles screen initialization, event processing, screen transitions,
    frame updates, rendering, and application shutdown.
    """
    _instance: 'GUI | None' = None

    def __new__(cls, *args: Any, **kwargs: Any) -> 'GUI':
        """Create and retain the single shared results instance."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        """Initialize the graphical user interface.

        Returns:
            None
        """
        py.init()

        self.width: int = 1300
        self.height: int = 900
        self.screen: py.Surface = py.display.set_mode(
            (self.width, self.height))

        self.running: bool = True
        self.current_screen: (
            MenuScreen | GameOverScreen | LeaderboardScreen
            | GameScreen | WonScreen | InstructionScreen) = MenuScreen(
                self.width, self.height)
        self.quit_message: py.Surface = py.image.load("assets/quite.png")
        self.quit: bool = False
        self.events: InputState = InputState()

    def close_request(self):
        if (self.events.close_requested
                or KEY_TO_ACTION[py.K_q] in self.events.held):
            self.quit = True

    def render(self) -> None:
        """run the graphical user interface.

        Returns:
            None
        """
        last_time: float = time.perf_counter()
        args: tuple[int, int] = (self.width, self.height)
        while self.running:
            poll_events(self.events)
            now: float = time.perf_counter()
            dt: float = min(now - last_time, 0.05)
            last_time = now
            next_screen = self.current_screen.next_screen
            self.close_request()
            self.current_screen.event_handler(self.events)
            self.current_screen.update(dt, self.screen)
            self.current_screen.draw(self.screen)

            if next_screen is not Screens.NONE:
                if next_screen == Screens.MENUSCREEN:
                    self.current_screen = MenuScreen(*args)
                elif next_screen == Screens.GAMESCREEN:
                    self.current_screen = GameScreen(*args)
                elif next_screen == Screens.LEADERBOARDSCREEN:
                    self.current_screen = LeaderboardScreen(*args)
                elif next_screen == Screens.GAMEOVERSCREEN:
                    self.current_screen = GameOverScreen(*args)
                elif next_screen == Screens.WONSCREEN:
                    self.current_screen = WonScreen(*args)
                elif next_screen == Screens.INSTRUCTIONSCREEN:
                    self.current_screen = InstructionScreen(*args)
                next_screen = Screens.NONE

            self.screen.blit(
                self.quit_message, (self.width - 200, self.height - 60))
            if (self.current_screen.quit or self.quit):
                break

            py.display.update()

        py.quit()
