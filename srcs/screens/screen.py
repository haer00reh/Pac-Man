from abc import ABC, abstractmethod
from enum import Enum
import pygame as py
from srcs.event_handler import InputState


class Colors(Enum):
    """Define the color constants used throughout the application."""
    WHITE = (255, 255, 255)
    GREY = py.Color("#818181")
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    YELLOW = (255, 255, 0)
    CYAN = (0, 255, 255)
    MAGENTA = (255, 0, 255)


class Screens(Enum):
    """Define the available application screens and the default screen state.
    """
    MENUSCREEN = 'MENUSCREEN'
    GAMESCREEN = 'GAMESCREEN'
    LEADERBOARDSCREEN = 'LEADERBOARDSCREEN'
    GAMEOVERSCREEN = 'GAMEOVERSCREEN'
    WONSCREEN = 'WONSCREEN'
    INSTRUCTIONSCREEN = 'INSTRUCTIONSCREEN'
    NONE = None


py.init()


def customFontSize(
    font: str | None = "assets/font/pixel.ttf", size: int = 30
) -> py.font.Font:
    """Create a Pygame font with a custom font file and size.

    Args:
        font: Path to the font file. Defaults to the application's pixel font.
        size: Font size in points.

    Returns:
        A Pygame font object configured with the specified font and size.
    """
    return py.font.Font(font, size)


class Font(Enum):
    """Provide predefined and customizable fonts for the application."""
    CUSTOM = customFontSize
    S1 = py.font.SysFont(None, 50)
    S2 = py.font.SysFont(None, 40)
    H1 = py.font.SysFont(None, 30)
    H2 = py.font.SysFont(None, 27)
    H3 = py.font.SysFont(None, 25)
    H4 = py.font.SysFont(None, 22)
    P = py.font.SysFont("arial", 16)

    def __call__(
        self, font: str | None = "assets/font/pixel.ttf", size: int = 30
    ) -> py.font.Font:
        """Create a custom font using the Font enum member as a callable.

        Args:
            font: Path to the font file. Defaults to the application's pixel
            font.
            size: Font size in points.

        Returns:
            A Pygame font object configured with the specified font and size.
        """
        return customFontSize(font, size)


class Screen(ABC):
    """Define the abstract interface for application screens.

    Requires subclasses to implement rendering, state updates, and event
    handling.
    """

    @abstractmethod
    def draw(self, screen: py.Surface) -> None:
        """Render the screen contents.

        Args:
            screen: Pygame surface on which the screen is rendered.

        Returns:
            None
        """
        pass

    @abstractmethod
    def update(self, dt: float, surface: py.Surface) -> None:
        """Update the screen state.

        Args:
            dt: Time elapsed since the previous frame, in seconds.
            surface: Pygame surface associated with the current screen.

        Returns:
            None
        """
        pass

    @abstractmethod
    def event_handler(self, events: InputState) -> None:
        """Process events received by the screen.

        Args:
            events: List of Pygame events to process.

        Returns:
            None
        """
        pass
