from srcs.screens.screen import Screen, Screens
import pygame as py
from srcs.button import Button
from srcs.event_handler import InputState


class MenuScreen(Screen):
    """Manage the main menu screen and its navigation buttons."""
    def __init__(self, w: int, h: int) -> None:
        """Initialize the main menu screen.

        Sets up the screen dimensions, heading image, and navigation buttons
        for starting the game, viewing the leaderboard, and exiting the
        application.
        """
        self.next_screen: Screens = Screens.NONE
        self.caption_text: str = "Menu"
        self.width: int = w
        self.height: int = h
        self.image: py.Surface = py.image.load(
            "assets/pacman_heading.png")
        self.quit: bool = False
        self.start_btn: Button = Button(
            (self.width // 2, (self.height // 2) - 50),
            py.image.load("assets/start_btn.png")
        )
        self.leaderboard_btn: Button = Button(
            (self.width // 2, (self.height // 2) + 30),
            py.image.load("assets/leaderboard_btn.png")
        )
        self.help_btn: Button = Button(
            (self.width // 2, (self.height // 2) + 120),
            py.image.load("assets/instructions_btn_last.png")
        )
        self.exit_btn: Button = Button(
            (self.width // 2, (self.height // 2) + 220),
            py.image.load("assets/exit_btn.png")
        )
        self.quit_message: py.Surface = py.image.load("assets/quit.png")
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
        screen.blit(self.image, ((self.width // 2) - (1000 // 2), 100))
        self.start_btn.draw(screen)
        self.leaderboard_btn.draw(screen)
        self.help_btn.draw(screen)
        self.exit_btn.draw(screen)
        screen.blit(
            self.quit_message, (self.width - 200, self.height - 60))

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

    def event_handler(self, events: InputState) -> None:
        """Handle mouse events for menu navigation.

        Checks whether any menu button has been clicked and updates the
        application state accordingly.

        Args:
            events: List of Pygame events to process.

        Returns:
            None
        """
        if self.start_btn.clicked(events):
            self.next_screen = Screens.GAMESCREEN
        if self.leaderboard_btn.clicked(events):
            self.next_screen = Screens.LEADERBOARDSCREEN
        if self.help_btn.clicked(events):
            self.next_screen = Screens.INSTRUCTIONSCREEN
        if self.exit_btn.clicked(events) or events.pressed("quit"):
            self.quit = True
