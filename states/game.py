from __future__ import annotations

from pygame import Event
from utils import *
if TYPE_CHECKING:
    from core.application import Application

from core.state import ApplicationState
from game_elements import Dice

class GameState(ApplicationState):
    def __init__(self, app: Application) -> None:
        super().__init__(app)

        self.clickable_sprites = pg.sprite.Group()

        self.dice = Dice(
            size=40,
            pos=(SCREENSIZE[0]//2, SCREENSIZE[1] // 2),
            click_grp=self.clickable_sprites,
        )

        self.font = pg.font.Font(None, 36)

        self.elapsed = 0.0
        self.position = Vector(100,300)
        self.velocity = Vector(200,120)

        self.radius = 25


    def pause_game(self) -> None:
        from states.popup_menu import PopUpMenu
        self.app.states.push(PopUpMenu(self.app))


    def handle_event(self, event: Event) -> None:
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                self.pause_game()

        if event.type == pg.MOUSEBUTTONDOWN:
            mpos = event.pos
            for sprite in self.clickable_sprites:
                if sprite.rect.collidepoint(mpos):
                    return sprite.on_click()


    def update(self, dt: float) -> None:
        self.dice.update(dt)

        self.elapsed += dt
        self.position += self.velocity * dt
        width, height = self.app.screen.get_size()

        if self.position.x < self.radius:
            self.position.x = self.radius
            self.velocity.x = abs(self.velocity.x)

        elif self.position.x > width - self.radius:
            self.position.x = width - self.radius
            self.velocity.x = -abs(self.velocity.x)

        if self.position.y < self.radius:
            self.position.y = self.radius
            self.velocity.y = abs(self.velocity.y)

        elif self.position.y > height - self.radius:
            self.position.y = height - self.radius
            self.velocity.y = -abs(self.velocity.y)


    def draw(self, surface: pg.Surface) -> None:
        surface.fill("#205040")
        self.dice.draw(surface)

        pg.draw.circle(
            surface,
            "gold",
            self.position,
            self.radius,
        )

        text = self.font.render(
            f"Elapsed: {self.elapsed:.1f}",
            True,
            '#FFFFFF'
        )

        surface.blit(text, (20,20))

