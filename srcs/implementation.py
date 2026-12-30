import pygame as py


class Box:
    """Initialize a rectangular box with a solid background color.

    Args:
        center (tuple[int, int]): The center coordinates of the box.
        w (int): The width of the box in pixels.
        h (int): The height of the box in pixels.
        color (tuple[int, int, int]): The RGB color used to fill the box.

    Returns:
        None: This constructor does not return a value.
    """
    def __init__(
        self,
        center: tuple[int, int],
        w: int,
        h: int,
        color: tuple[int, int, int] = (0, 0, 0),
    ) -> None:
        self.center = center
        self.w = w
        self.h = h
        self.top_left = (center[0] - w // 2, center[1] - h // 2)

        self.img = py.Surface((w, h))
        pixels = py.surfarray.pixels3d(self.img)  # (w, h, 3)
        pixels[:, :] = color
        del pixels  # release surface lock before blitting

    def draw(self, screen: py.Surface) -> None:
        """Draw the box onto the specified Pygame surface.

        Args:
            screen (py.Surface): The surface on which to draw the box.

        Returns:
            None: This method does not return a value.
        """
        screen.blit(self.img, self.top_left)
