from typing import Tuple
import pygame as pyg
from srcs.event_handler import InputState


class Button:
    """Represent an interactive graphical button with hover animations and
    click detection."""
    def __init__(
        self,
        coordinate: Tuple[int, int],
        img: pyg.Surface,
        w: int = 300,
        h: int = 70,
    ) -> None:
        """Initialize a button with its position, dimensions, and visual
        properties.

        Configures the button rectangle, colors, font, label, and initial
        animation state.

        Args:
            coordinate: Center position of the button as an (x, y) tuple.
            text: Text displayed inside the button.
            w: Button width in pixels. Defaults to 300.
            h: Button height in pixels. Defaults to 70.

        Returns:
            None
        """
        self.w: int = w
        self.h: int = h
        self.img: pyg.Surface = img
        self.coordinate: Tuple[int, int] = (
            coordinate[0] - self.w // 2, coordinate[1])

    def draw(self, screen: pyg.Surface) -> None:
        """Render the button and its visual elements.

        Draws the button background, animated border, text shadow, and label
        onto the provided Pygame surface.

        Args:
            screen: Pygame surface on which the button is rendered.

        Returns:
            None
        """
        screen.blit(self.img, self.coordinate)

    def collidepoint(self, px: int, py: int) -> bool:
        """Check whether a point lies within the object's rectangular
            boundaries.

        Args:
            px (int): The x-coordinate of the point.
            py (int): The y-coordinate of the point.

        Returns:
            bool: True if the point is inside the rectangle, False otherwise.
        """
        return bool(
            self.coordinate[0] <= px < self.coordinate[0] + self.w
            and self.coordinate[1] <= py < self.coordinate[1] + self.h
        )

    def clicked(self, e: InputState) -> bool:
        """Check whether the button was clicked using the left mouse button.

        Verifies that the event is a left-button mouse press occurring
        within the button's rectangular boundaries.

        Args:
            e: Pygame event to evaluate.

        Returns:
            True if the event represents a left-click inside the button,
            otherwise False.
        """
        return (
            e.pressed("mouse_left")
            and self.collidepoint(*e.mouse_pos)
        )
