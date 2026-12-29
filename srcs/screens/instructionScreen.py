from srcs.screens.screen import Screen, Screens
from srcs.screens.screen import Font
import pygame as py
from typing import List
from srcs.event_handler import InputState


class InstructionScreen(Screen):
    """Manage the instructions screen and its navigation buttons."""
    def __init__(self, w: int, h: int) -> None:
        """Initialize the Instructions screen drawer+

        Sets up the screen dimensions, heading image, and navigation buttons
        for starting the game, viewing the leaderboard, and exiting the
        application.
        """
        self.next_screen: Screens = Screens.NONE
        self.caption_text: str = "Help"
        self.head: py.Surface = Font.CUSTOM(size=40).render(
            "Instructions", True, "white"
        )
        self.game_insturctions: List[str] = [
            "- ↑ Up Arrow: Move North",
            "- ↓ Down Arrow: Move South",
            "- ← Left Arrow: Move West",
            "- → Right Arrow: Move East",
        ]
        self.game_cheats: List[str] = [
            "[N] : Skip to the next level",
            "[B] : Go back to the previous level",
            "[I] : Toggle invincibility",
            "[F] : Toggle ghost freezing",
            "[S] : Toggle frightened mode",
        ]
        self.w: int = w
        self.h: int = h
        self.how_to_play: py.Surface = Font.CUSTOM(size=20).render(
            "how to play", True, 'yellow'
        )
        self.cheats: py.Surface = Font.CUSTOM(size=20).render(
            "Cheat Modes", True, 'yellow'
        )
        self.message: py.Surface = Font.CUSTOM(size=25).render(
            "[SPACE]: menu", True, 'yellow'
        )
        self.quit: bool = False
        self.quit_message: py.Surface = py.image.load("assets/quit.png")
        py.display.set_caption(self.caption_text)

    def draw(self, screen: py.Surface) -> None:
        """Render the instructions content.

        Draws the background, heading image, and navigation buttons, then
        updates each button's hover state based on the current mouse position.

        Args:
            screen: Pygame surface on which the menu is rendered.

        Returns:
            None
        """
        screen.fill("black")
        screen.blit(self.head, self.head.get_rect(center=(self.w // 2, 200)))
        screen.blit(
            self.how_to_play,
            self.how_to_play.get_rect(
                center=(self.w // 3, 400))
                )
        screen.blit(
            self.cheats,
            self.cheats.get_rect(
                center=((self.w * 2) // 3, 400)
                ))
        self.get_game_instructions(screen)
        self.get_cheats(screen)
        screen.blit(
            self.message,
            self.message.get_rect(
                center=(self.w * 3 // 5, self.h - 30))
        )
        screen.blit(
            self.quit_message, (self.w - 200, self.h - 60))

    def update(self, dt: float, surface: py.Surface) -> None:
        """Update the instructions screen state.

        This screen does not require continuous state updates.

        Args:
            dt: Time elapsed since the previous frame, in seconds.
            surface: Pygame surface associated with the current screen.

        Returns:
            None
        """
        pass

    def event_handler(self, e: InputState) -> None:
        """Handle events on screen.

        Args:
            events: List of Pygame events to process.

        Returns:
            None
        """
        if e.pressed('space'):
            self.next_screen = Screens.MENUSCREEN
        if e.pressed('quit'):
            self.quit = True

    def get_game_instructions(self, sc: py.Surface) -> None:
        """ get and draw gameplay instructions
        Args:
            sc: screen
        Returns:
            None
        """
        obj: py.Surface
        for i, e in enumerate(self.game_insturctions):
            obj = Font.CUSTOM(size=10).render(
                e, True, 'white'
            )
            sc.blit(
                obj,
                (obj.get_rect(center=(self.w // 3, (self.h // 2) + (i * 20))))
                )

    def get_cheats(self, sc: py.Surface) -> None:
        """ get and draw cheats instructions
        Args:
            sc: screen
        Returns:
            None
        """
        obj: py.Surface
        for i, e in enumerate(self.game_cheats):
            obj = Font.CUSTOM(size=10).render(
                e, True, 'white'
            )
            sc.blit(
                obj,
                (obj.get_rect(center=((self.w * 2) // 3,
                                      (self.h // 2) + (i * 20))))
                )
