import pygame as py
from typing import List
import time
from event_handler import InputState, poll_events, KEY_TO_ACTION


class GUI:
    """Manage the Pygame application window and main event loop.

    Handles screen initialization, event processing, screen transitions,
    frame updates, rendering, and application shutdown.
    """
    def __init__(self) -> None:
        """Initialize and run the graphical user interface.

        Returns:
            None
        """
        py.init()

        width: int = 300
        height: int = 300
        self.screen: py.Surface = py.display.set_mode((width, height))

        self.running: bool = True

        self.quit: bool = False
        self.events: InputState = InputState()

    def render(self) -> None:
        last_time: float = time.perf_counter()

        while self.running:
            # events: List[py.event.Event] = py.event.get()
            now: float = time.perf_counter()
            dt: float = min(now - last_time, 0.05)
            last_time = now

            poll_events(self.events)

            if self.events.close_requested or KEY_TO_ACTION[py.K_q] in self.events.held:
                self.running = False
            py.display.update()

        py.quit()


def main() -> None:
    gui = GUI()
    gui.render()


main()
