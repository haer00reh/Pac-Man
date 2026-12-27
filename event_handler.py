from dataclasses import dataclass, field
import pygame as py


@dataclass
class InputState:
    held: set[str] = field(default_factory=set)
    just_pressed: set[str] = field(default_factory=set)
    just_released: set[str] = field(default_factory=set)
    mouse_pos: tuple[int, int] = (0, 0)
    close_requested: bool = False
    unicode: str = ''

    def begin_frame(self) -> None:
        self.just_pressed.clear()
        self.just_released.clear()

    def on_key(self, action: str, pressed: bool) -> None:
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
        self.mouse_pos = pos
        if button == 1:
            self.on_key("mouse_left", pressed)

    def on_mouse_move(self, pos: tuple[int, int]) -> None:
        self.mouse_pos = pos

    def on_close(self) -> None:
        self.close_requested = True


KEY_TO_ACTION = {
    py.K_q: "quit",
    py.K_LEFT: "left",
    py.K_RIGHT: "right",
    py.K_UP: "up",
    py.K_DOWN: "down",
    py.MOUSEBUTTONDOWN: "mouse_left",
    py.K_SPACE: "space"

}


def poll_events(state: InputState) -> None:
    state.begin_frame()
    for event in py.event.get():
        if event.type == py.QUIT:
            state.on_close()
        elif event.type == py.KEYDOWN:
            action = KEY_TO_ACTION.get(event.key)
            if action:
                state.on_key(action, True)
            state.unicode = event.unicode
        elif event.type == py.KEYUP:
            action = KEY_TO_ACTION.get(event.key)
            if action:
                state.on_key(action, False)
        elif event.type == py.MOUSEBUTTONDOWN:
            state.on_mouse_button(event.button, True, event.pos)
        elif event.type == py.MOUSEBUTTONUP:
            state.on_mouse_button(event.button, False, event.pos)
        elif event.type == py.MOUSEMOTION:
            state.on_mouse_move(event.pos)
