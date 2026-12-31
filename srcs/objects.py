from collections import deque
from pydantic import BaseModel

FULL_WALL = 15

DIRECTIONS = [
    (0, -1, 1, 4),   # North
    (1, 0, 2, 8),    # East
    (0, 1, 4, 1),    # South
    (-1, 0, 8, 2),   # West
]


def open_neighbors(x: int, y: int, maze: list[list[int]]
                   ) -> list[tuple[int, int]]:
    """Return tiles reachable from a position without crossing a wall.

    Args:
        x: Horizontal grid coordinate.
        y: Vertical grid coordinate.
        maze: Maze represented as wall-bit integers.

    Returns:
        Coordinates of the open neighboring tiles.
    """
    result = []

    for dx, dy, wall, opposite_wall in DIRECTIONS:
        nx, ny = x + dx, y + dy
        if not (0 <= ny < len(maze) and 0 <= nx < len(maze[0])):
            continue
        if maze[y][x] & wall:
            continue
        if maze[ny][nx] & opposite_wall:
            continue
        result.append((nx, ny))
    return result


class Pacman(BaseModel):
    """Represent Pac-Man's grid, visual, direction, and state data."""

    x: int
    y: int
    prev_x: int = 0
    prev_y: int = 0
    visual_y: float = 0.0
    visual_x: float = 0.0
    state: str
    direction: tuple[int, int] = (0, 0)


class PacGum(BaseModel):
    """Represent a standard collectible Pac-Gum."""

    x: int
    y: int
    score: int = 0
    eaten: bool


class SuperPacGum(PacGum):
    """Represent a large collectible that frightens ghosts."""

    pass


class Ghost(BaseModel):
    """Represent shared ghost state and movement behavior."""

    x: int
    y: int
    prev_x: int = 0
    prev_y: int = 0
    visual_x: float
    visual_y: float
    start_x: int
    start_y: int
    pacman: Pacman
    frozen: bool = False
    state: str
    edible: bool = False
    score: int = 0

    def respawn(self) -> None:
        """Reset this ghost to its starting position and alive state."""
        self.x = self.start_x
        self.y = self.start_y
        self.prev_x = self.start_x
        self.prev_y = self.start_y
        self.visual_x = float(self.start_x)
        self.visual_y = float(self.start_y)
        self.state = "alive"
        self.edible = False

    def get_ahead_position(self, distance: int) -> tuple[int, int]:
        """Return Pac-Man's position projected ahead by a tile distance.

        Args:
            distance: Number of tiles to project ahead.

        Returns:
            Projected Pac-Man grid coordinates.
        """
        dx, dy = self.pacman.direction
        return (self.pacman.x + dx * distance, self.pacman.y + dy * distance)

    def get_target(self, blinky: "Ghost | None" = None) -> tuple[int, int]:
        """Return the default target, Pac-Man's current position.

        Args:
            blinky: Optional Blinky ghost reference used by specialized ghosts.

        Returns:
            Pac-Man's current grid coordinates.
        """
        return self.pacman.x, self.pacman.y

    def snap_to_valid(self, target: tuple[int, int],
                      maze: list[list[int]]) -> tuple[int, int]:
        """Snap a target outside the walkable maze to the nearest valid tile.

        Args:
            target: Target grid coordinates.
            maze: Maze represented as wall-bit integers.

        Returns:
            Valid grid coordinates nearest to the target.
        """
        tx, ty = target
        if (0 <= ty < len(maze) and 0 <= tx < len(maze[0])
                and maze[ty][tx] != FULL_WALL):
            return target
        return min(
            ((x, y) for y, row in enumerate(maze)
             for x, cell in enumerate(row) if cell != FULL_WALL),
            key=lambda p: (p[0] - tx) ** 2 + (p[1] - ty) ** 2,
        )

    def move(
        self,
        start: tuple[int, int],
        goal: tuple[int, int],
        maze: list[list[int]],
    ) -> tuple[int, int] | None:
        """Return the next tile on the shortest path to a goal.

        Args:
            start: Starting grid coordinates.
            goal: Destination grid coordinates.
            maze: Maze represented as wall-bit integers.

        Returns:
            Next grid coordinate on the shortest path, or None when no path
            exists.
        """
        if start == goal:
            return start
        queue = deque([start])
        graph: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
        while queue:
            x, y = queue.popleft()
            if (x, y) == goal:
                current = goal
                while graph[current] != start:
                    parent = graph[current]
                    assert parent is not None
                    current = parent
                return current
            for neighbor in open_neighbors(x, y, maze):
                if neighbor in graph:
                    continue
                graph[neighbor] = (x, y)
                queue.append(neighbor)
        return None

    def chase(self, maze: list[list[int]], blinky: "Ghost | None" = None
              ) -> None:
        """Move one tile toward this ghost's computed target.

        Args:
            maze: Maze represented as wall-bit integers.
            blinky: Optional Blinky ghost reference used to compute the target.
        """
        target = self.snap_to_valid(self.get_target(blinky), maze)
        step = self.move((self.x, self.y), target, maze)
        if step is not None:
            self.prev_x = self.x
            self.prev_y = self.y
            self.x, self.y = step

    def run(self, maze: list[list[int]]) -> None:
        """Move an edible ghost toward the farthest open neighboring tile.

        Args:
            maze: Maze represented as wall-bit integers.
        """
        options = open_neighbors(self.x, self.y, maze)
        if options:
            self.prev_x = self.x
            self.prev_y = self.y
            farthest = max(options, key=lambda pos:
                           (pos[0] - self.pacman.x) ** 2 +
                           (pos[1] - self.pacman.y) ** 2)
            self.x, self.y = farthest
