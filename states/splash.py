from __future__ import annotations

from pygame import Event, Surface
from core.application import Application
from utils import *
if TYPE_CHECKING:
    from core.application import Application

from core.state import ApplicationState

class SplashScreen(ApplicationState):
    def __init__(self, app: Application) -> None:
        super().__init__(app)

        self.elapsed = 0.0

        self.font = pg.font.Font(None, 80)
        self.title_img = self.font.render(
            TITLE, True, 'white'
        )

    def on_enter(self) -> None:
        self.elapsed = 0.0

    def advance(self) -> None:
        from states.title_menu import TitleMenu
        self.app.states.replace(TitleMenu(self.app))

    def handle_event(self, event: Event) -> None:
        if event.type in (pg.KEYDOWN, pg.MOUSEBUTTONDOWN):
            self.advance()

    def update(self, dt: float) -> None:
        self.elapsed += dt

        if self.elapsed >= SPLASH_DURATION:
            self.advance()

    def draw(self, surface: Surface) -> None:
        surface.fill('black')

        rect = self.title_img.get_frect(
            center=surface.get_frect().center
        )

        surface.blit(self.title_img, rect)