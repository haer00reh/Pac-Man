import pygame as py


class Box:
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
        screen.blit(self.img, self.top_left)
