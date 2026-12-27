from srcs.screens.screen import Screen, Screens, Font
from srcs.drawer import Drawer
import pygame as py
from srcs.game import Game, Cheats
import sys
from srcs.game import Direction
from srcs.config import GameResults
from typing import Tuple
from srcs.button import Button
from srcs.event_handler import InputState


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


class GameScreen(Screen):
    """Manage the main gameplay screen, including rendering, updates, and
    input handling.
    """

    def __init__(self, w: int, h: int) -> None:
        """Initialize the game screen.

        Creates and configures the game instance, initializes the screen
        dimensions,
        sets up the maze drawer, and initializes the screen timer.
        """
        self.next_screen: Screens = Screens.NONE
        self.quit: bool = False
        self.game: Game = Game()
        self.game.setup(sys.argv[1] if len(sys.argv) > 1 else None)
        self.w: int = w
        self.h: int = h
        self.caption_text: str = "Game Screen"
        self.drawer: Drawer = Drawer(self.game)
        py.display.set_caption(self.caption_text)
        self.timer: float = 0
        self.pause_action: bool = False
        # self.menu_btn: Button = Button(
        #     ((self.w * 1) // 3, (self.h // 2)),
        #     "Menu".upper()
        # )
        # self.resume_btn: Button = Button(
        #     ((self.w * 2) // 3, (self.h // 2)),
        #     "resume".upper()
        # )

    def get_score(self) -> py.Surface:
        """Render the player's current score.

        Returns:
            A Pygame surface containing the player's score.
        """
        return (Font.CUSTOM(size=15).render(
            f"SCORE :  {self.game.state.score}",
            True,
            'yellow'
        ))

    def get_timer(self) -> py.Surface:
        """Render the remaining game time.

        Returns:
            A Pygame surface containing the remaining time in seconds.
        """
        return (Font.CUSTOM(size=15).render(
            f"TIMER :  {int(self.game.time_left)}",
            True,
            'yellow'
        ))

    def get_level(self) -> py.Surface:
        """Render the current game level.

        Returns:
            A Pygame surface containing the current level number.
        """
        return (Font.CUSTOM(size=15).render(
            f"LEVEL  :  {self.game.level_index + 1}",
            True,
            'yellow'
        ))

    def get_lives(self) -> py.Surface:
        """Render the player's remaining lives.

        Returns:
            A Pygame surface containing the number of remaining lives.
        """
        return (Font.CUSTOM(size=15).render(
            f"LIVES  :  {self.game.state.lives}",
            True,
            'yellow'
        ))

    def draw(self, screen: py.Surface) -> None:
        """Render the game screen and its interface elements.

        Draws the maze, score, timer, current level, and remaining lives.

        Args:
            screen: Pygame surface on which the game screen is rendered.

        Returns:
            None
        """
        if (self.pause_action):
            self.pause_screen(screen)
            return
        screen.fill((0, 0, 0))
        self.drawer.draw_maze(screen)
        score = self.get_score()
        timer = self.get_timer()
        level = self.get_level()
        lives = self.get_lives()
        screen.blit(timer, (50, self.h // 4))
        screen.blit(score, (50, (self.h // 4) + 100))
        screen.blit(level, (50, (self.h // 4) + 200))
        screen.blit(lives, (50, (self.h // 4) + 300))

    def update(self, dt: float, surface: py.Surface) -> None:
        """Update the game state and handle gameplay transitions.

        Updates the game logic, controls the maze animation timing, handles
        level completion, and determines whether to transition to the game-over
        or victory screen. Stores the final game results when a transition
        occurs.

        Args:
            dt: Time elapsed since the previous frame, in seconds.
            surface: Pygame surface used for updating the drawer.

        Returns:
            None
        """
        if (self.pause_action):
            return
        self.game.update(dt)
        if self.timer >= 0.12:
            self.timer = 0
            self.drawer.togle = not self.drawer.togle
        else:
            self.timer += dt
        if self.game.level_completed is True:
            self.drawer.update(self.game, surface)
            self.game.level_completed = False
            self.game.level_completed = False
        if (self.game.status == "game_over"):
            self.next_screen = Screens.GAMEOVERSCREEN
        if (self.game.status == "won"):
            self.next_screen = Screens.WONSCREEN
        if self.next_screen is not Screens.NONE.value:
            GameResults(
                self.game.state.score,
                self.game.level_index + 1,
                self.game.config.highscore_file
                )

    def toggle_cheat(self, cheat: Cheats) -> None:
        """Toggle a cheat option when cheats are enabled.

        Changes the activation state of the specified cheat.

        Args:
            cheat: Cheat option whose activation state should be toggled.

        Returns:
            None
        """
        if self.game.cheats_enabled:
            self.game.cheats[cheat] = not self.game.cheats[cheat]

    def event_handler(self, events: InputState) -> None:
    #     """Handle keyboard events during gameplay.

    #     Maps directional keys to player movement and designated keys to
    #     gameplay cheat options.

    #     Args:
    #         events: List of Pygame events to process.

    #     Returns:
    #         None
    #     """
        if "space" in events.just_pressed:
            self.pause_action = not self.pause_action
    #     for e in events:
    #         if self.pause_action and e.type == py.MOUSEBUTTONDOWN:
    #             if self.resume_btn.clicked(e):
    #                 self.pause_action = not self.pause_action
    #             if self.menu_btn.clicked(e):
    #                 self.next_screen = Screens.MENUSCREEN
    #         if e.type == py.KEYDOWN:
    #             if e.key == py.K_LEFT:
    #                 self.game.set_direction(Direction.WEST)
    #             elif e.key == py.K_RIGHT:
    #                 self.game.set_direction(Direction.EAST)
    #             elif e.key == py.K_UP:
    #                 self.game.set_direction(Direction.NORTH)
    #             elif e.key == py.K_DOWN:
    #                 self.game.set_direction(Direction.SOUTH)
    #             elif e.key == py.K_n:
    #                 self.toggle_cheat(Cheats.SKIP_LEVEL)
    #             elif e.key == py.K_i:
    #                 self.toggle_cheat(Cheats.INVINCIBLE)
    #             elif e.key == py.K_f:
    #                 self.toggle_cheat(Cheats.FREEZE_GHOSTS)
    #             elif e.key == py.K_b:
    #                 self.toggle_cheat(Cheats.BACK_SKIP)
    #             elif e.key == py.K_s:
    #                 self.toggle_cheat(Cheats.FRIGHTEN)
    #             elif e.key == py.K_SPACE:
    #                 self.pause_action = not self.pause_action

    def pause_screen(self, sc: py.Surface):
        w: int = 800
        h: int = 400
        center: Tuple[int, int] = (self.w // 2, self.h // 2)
        box = Box(center, w, h, (0, 0, 0))
        box.draw(sc)
        # self.menu_btn.draw(sc)
        # self.resume_btn.draw(sc)

        py.display.flip()


