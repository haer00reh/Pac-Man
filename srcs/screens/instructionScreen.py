from srcs.screens.screen import Screen, Screens
from srcs.screens.screen import Font
import pygame as py


class InstructionScreen(Screen):
    """Manage the main menu screen and its navigation buttons."""
    def __init__(self) -> None:
        """Initialize the main menu screen.

        Sets up the screen dimensions, heading image, and navigation buttons
        for starting the game, viewing the leaderboard, and exiting the
        application.
        """
        self.next_screen: Screens = Screens.NONE
        self.caption_text: str = "Help"
        self.head: py.Surface = Font.CUSTOM(size=40).render(
            "Instructions", True, "white"
        )
        self.w: int
        self.h: int
        self.w, self.h = py.display.get_window_size()
        self.how_to_play: py.Surface = Font.CUSTOM(size=20).render(
            "how to play", True, 'yellow'
        )
        self.inst: py.Surface = Font.CUSTOM(size=10).render(
            ("- test"), True, 'white'
        )
        self.quit: bool = False

        py.display.set_caption(self.caption_text)

    def draw(self, screen: py.Surface) -> None:
        """Render the main menu and update button hover states.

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
            self.inst,
            self.inst.get_rect(
                center=(self.w // 3, 430))
                )

    def update(self, dt: float, surface: py.Surface) -> None:
        """Update the main menu screen state.

        This screen does not require continuous state updates.

        Args:
            dt: Time elapsed since the previous frame, in seconds.
            surface: Pygame surface associated with the current screen.

        Returns:
            None
        """
        pass

    def event_handler(self, events: list[py.event.Event]) -> None:
        """Handle mouse events for menu navigation.

        Checks whether any menu button has been clicked and updates the
        application state accordingly.

        Args:
            events: List of Pygame events to process.

        Returns:
            None
        """
        pass
