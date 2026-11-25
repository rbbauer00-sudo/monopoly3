from __future__ import annotations
from utils import *
if TYPE_CHECKING:
    from core.application import Application

class ApplicationState(ABC):
    transparent: bool = False

    def __init__(self, app: Application) -> None:
        self.app = app

    def on_enter(self) -> None:
        pass

    def on_exit(self) -> None:
        pass

    def on_pause(self) -> None:
        pass

    def on_resume(self) -> None:
        pass

    @abstractmethod
    def handle_event(self, event: pg.event.Event) -> None:
        pass

    @abstractmethod
    def update(self, dt: float) -> None:
        pass

    @abstractmethod
    def draw(self, surface: pg.Surface) -> None:
        pass