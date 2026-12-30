from dataclasses import dataclass, field
import pygame as py


@dataclass
class InputState:
    """Store the current input state and track input events across frames.

    Attributes:
        held (set[str]): Actions currently being held.
        just_pressed (set[str]): Actions pressed during the current frame.
        just_released (set[str]): Actions released during the current frame.
        unicode (str): Unicode character associated with the latest key event.
        mouse_pos (tuple[int, int]): Current mouse cursor position.
        close_requested (bool): Whether a window-close event was requested.
    """
    held: set[str] = field(default_factory=set)
    just_pressed: set[str] = field(default_factory=set)
    just_released: set[str] = field(default_factory=set)
    unicode: str = ""
    mouse_pos: tuple[int, int] = (0, 0)
    close_requested: bool = False

    def begin_frame(self) -> None:
        """Reset per-frame input events while preserving held actions.

        Returns:
            None: This method does not return a value.
        """
        self.just_pressed.clear()
        self.just_released.clear()
        self.unicode = ""

    def on_key(self, action: str, pressed: bool) -> None:
        """Update the state of a keyboard or mouse action.

        Args:
            action (str): The action identifier.
            pressed (bool): Whether the action is currently pressed.

        Returns:
            None: This method does not return a value.
        """
        if pressed:
            if action not in self.held:
                self.just_pressed.add(action)
            self.held.add(action)
        else:
            if action in self.held:
                self.just_released.add(action)
            self.held.discard(action)

    def on_mouse_button(self, button: int, pressed: bool,
                        pos: tuple[int, int]) -> None:
        """Update the mouse position and track left-button input.

        Args:
            button (int): The identifier of the mouse button.
            pressed (bool): Whether the button is pressed or released.
            pos (tuple[int, int]): The current mouse cursor position.

        Returns:
            None: This method does not return a value.
        """
        self.mouse_pos = pos
        if button == 1:
            self.on_key("mouse_left", pressed)

    def on_mouse_move(self, pos: tuple[int, int]) -> None:
        """Update the current mouse cursor position.

        Args:
            pos (tuple[int, int]): The new mouse cursor position.

        Returns:
            None: This method does not return a value.
        """
        self.mouse_pos = pos

    def on_close(self) -> None:
        """Mark that a window-close event has been requested.

        Returns:
            None: This method does not return a value.
        """
        self.close_requested = True

    def pressed(self, action: str) -> bool:
        """Check whether an action was pressed during the current frame.

        Args:
            action (str): The action identifier to check.

        Returns:
            bool: True if the action was just pressed, False otherwise.
        """
        return bool(action in self.just_pressed)


KEY_TO_ACTION = {
    py.K_q: "quit",
    py.K_LEFT: "left",
    py.K_RIGHT: "right",
    py.K_UP: "up",
    py.K_DOWN: "down",
    py.MOUSEBUTTONDOWN: "mouse_left",
    py.K_SPACE: "space",
    py.K_n: "n",
    py.K_b: "b",
    py.K_f: "f",
    py.K_s: "s",
    py.K_i: "i",
    py.K_RETURN: "return",
    py.K_BACKSPACE: "backspace"

}


def poll_events(state: InputState) -> None:
    """Process Pygame events and update the input state.

    Args:
        state (InputState): The input state object to update.

    Returns:
        None: This function does not return a value.
    """
    state.begin_frame()
    for event in py.event.get():
        if event.type == py.QUIT:
            state.on_close()
        elif event.type == py.KEYDOWN:
            action = KEY_TO_ACTION.get(event.key)
            if action:
                state.on_key(action, True)
        elif event.type == py.KEYUP:
            action = KEY_TO_ACTION.get(event.key)
            if action:
                state.on_key(action, False)
            state.unicode = event.unicode
        elif event.type == py.MOUSEBUTTONDOWN:
            state.on_mouse_button(event.button, True, event.pos)
        elif event.type == py.MOUSEBUTTONUP:
            state.on_mouse_button(event.button, False, event.pos)
        elif event.type == py.MOUSEMOTION:
            state.on_mouse_move(event.pos)
