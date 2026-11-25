from __future__ import annotations

from pygame import Event
from utils import *
if TYPE_CHECKING:
    from core.application import Application

from core.state import ApplicationState

class PopUpMenu(ApplicationState):
    transparent = True

    def __init__(self, app: Application) -> None:
        super().__init__(app)

        self.font = pg.font.Font(None, 36)
        self.title_font = pg.font.Font(None, 64)

        self.overlay = pg.Surface(
            self.app.screen.get_size(),
            pg.SRCALPHA,
        )

        self.overlay.fill((0,0,0,150))

    def resume_game(self) -> None:
        self.app.states.pop()

    def return_to_title(self) -> None:
        from states.title_menu import TitleMenu

        self.app.states.reset(TitleMenu(self.app))

    def handle_event(self, event: Event) -> None:
        if event.type == pg.KEYDOWN:
            match event.key:
                case pg.K_ESCAPE | pg.K_RETURN:
                    self.resume_game()

                case pg.K_t:
                    self.return_to_title()

                case pg.K_q:
                    self.app.quit()

    def update(self, dt: float) -> None:
        pass

    def draw(self, surface: pg.Surface) -> None:
        surface.blit(self.overlay, (0, 0))

        panel = pg.Rect(0, 0, 400, 300)
        panel.center = surface.get_rect().center

        pg.draw.rect(
            surface,
            "#303040",
            panel,
            border_radius=12,
        )

        pg.draw.rect(
            surface,
            "white",
            panel,
            width=2,
            border_radius=12,
        )

        title = self.title_font.render(
            "Paused", True, "white"
        )

        surface.blit(
            title,
            title.get_rect(
                center=(panel.centerx, panel.top + 50)
            ),
        )

        options = (
            "ESC - Resume",
            "T - Title Menu",
            "Q - Quit",
        )

        for i, option in enumerate(options):
            text = self.font.render(
                option, True, "white"
            )

            rect = text.get_rect(
                center=(
                    panel.centerx,
                    panel.top + 125 + i * 50,
                )
            )

            surface.blit(text, rect)

