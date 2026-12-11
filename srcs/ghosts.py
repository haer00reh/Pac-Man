from srcs.objects import Ghost


class Blinky(Ghost):
    """Target Pac-Man directly."""

    def get_target(self, blinky: Ghost | None = None) -> tuple[int, int]:
        """Return Pac-Man's current grid position."""
        return self.pacman.x, self.pacman.y


class Pinky(Ghost):
    """Target the tile ahead of Pac-Man."""

    def get_target(self, blinky: Ghost | None = None) -> tuple[int, int]:
        """Return a position four tiles ahead of Pac-Man."""
        return self.get_ahead_position(4)


class Inky(Ghost):
    """Target a position derived from Pac-Man and Blinky."""

    def get_target(self, blinky: Ghost | None = None) -> tuple[int, int]:
        """Return Inky's vector-based target or Pac-Man as a fallback."""
        ax, ay = self.get_ahead_position(2)
        if blinky is None:
            return self.pacman.x, self.pacman.y
        return 2 * ax - blinky.x, 2 * ay - blinky.y


class Clyde(Ghost):
    """Chase Pac-Man unless close enough to retreat to its start."""

    def get_target(self, blinky: Ghost | None = None) -> tuple[int, int]:
        """Return the scatter position near Clyde or Pac-Man's position."""
        distance = ((self.pacman.x - self.x) ** 2
                    + (self.pacman.y - self.y) ** 2) ** 0.5
        if distance < 8:
            return self.start_x, self.start_y
        return self.pacman.x, self.pacman.y
