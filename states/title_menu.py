from __future__ import annotations

from pygame import Event, Surface
from utils import *
if TYPE_CHECKING:
    from core.application import Application

from core.state import ApplicationState


class TitleMenu(ApplicationState):
    def __init__(self, app: Application) -> None:
        super().__init__(app)

        self.title_font = pg.font.Font(None, 80)
        self.menu_font = pg.font.Font(None, 36)

        self.title_surf = self.title_font.render(
            TITLE, True, 'white'
        )

        self.play_surf = self.menu_font.render(
            "Enter - New Game", True, 'white'
        )

        self.quit_surf = self.menu_font.render(
            "ESC - Quit", True, 'white'
        )


    def start_game(self) -> None:
        from states.game import GameState
        self.app.states.replace(GameState(self.app))


    def handle_event(self, event: Event) -> None:
        if event.type == pg.KEYDOWN:
            match event.key:
                case pg.K_RETURN:
                    self.start_game()

                case pg.K_ESCAPE:
                    self.app.quit()


    def update(self, dt: float) -> None:
        pass


    def draw(self, surface: Surface) -> None:
        surface.fill("#203040")

        cx, cy = surface.get_frect().center

        surface.blit(
            self.title_surf,
            self.title_surf.get_frect(
                center=(cx, cy - 100)
            )
        )

        surface.blit(
            self.play_surf,
            self.play_surf.get_frect(
                center=(cx, cy)
            )
        )

        surface.blit(
            self.quit_surf,
            self.quit_surf.get_frect(
                center=(cx, cy + 50)
            )
        )


