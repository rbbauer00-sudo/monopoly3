from typing import Any

from utils import *

from core.state import ApplicationState

class StateMachine:
    def __init__(self) -> None:
        self._stack: list[ApplicationState] = []

    @property
    def current(self) -> ApplicationState | None:
        if self._stack:
            return self._stack[-1]
        return None

    @property
    def depth(self) -> int:
        return len(self._stack)

    @property
    def empty(self) -> bool:
        return not self._stack

    def push(self, state: ApplicationState) -> None:
        if self.current is not None:
            self.current.on_pause()

        self._stack.append(state)
        state.on_enter()

    def pop(self) -> None:
        if self.empty:
            return

        state = self._stack.pop()
        state.on_exit()

        if self.current is not None:
            self.current.on_resume()

    def replace(self, state: ApplicationState) -> None:
        if not self.empty:
            old_state = self._stack.pop()
            old_state.on_exit()

        self._stack.append(state)
        state.on_enter()

    def clear(self) -> None:
        while self._stack:
            state = self._stack.pop()
            state.on_exit()

    def reset(self, state: ApplicationState) -> None:
        self.clear()
        self.push(state)


    def handle_event(self, event: pg.event.Event) -> None:
        if self.current is not None:
            self.current.handle_event(event)

    def update(self, dt: float) -> None:
        if self.current is not None:
            self.current.update(dt)

    def draw(self, surface: pg.Surface) -> None:
        if self.empty:
            return

        start_index = len(self._stack) - 1

        while (
            start_index > 0
            and self._stack[start_index].transparent
        ):
            start_index -=1

        for state in self._stack[start_index:]:
            state.draw(surface)
            
                    