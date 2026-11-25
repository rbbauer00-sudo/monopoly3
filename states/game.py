from utils import *
from core import Application, ApplicationState
from game_elements import Dice


class GameState(ApplicationState):
    def __init__(self, app: Application) -> None:
        super().__init__(app)

        self.clickable_sprites = SpriteGroup()

        self.dice = Dice(
            size=40,
            pos=(SCREENSIZE[0]//2, SCREENSIZE[1] // 2),
            click_grp=self.clickable_sprites,
        )


    def pause_game(self) -> None:
        from states.popup_menu import PopUpMenu
        self.app.states.push(PopUpMenu(self.app))


    def handle_event(self, event: Event) -> None:
        if event.type == pg.KEYDOWN:
            match event.key:
                case pg.K_ESCAPE:
                    self.pause_game()
                
                case pg.K_BACKSPACE:
                    self.app.quit()

        if event.type == pg.MOUSEBUTTONDOWN:
            mpos = event.pos
            for sprite in self.clickable_sprites:
                if sprite.rect.collidepoint(mpos):
                    return sprite.on_click()


    def update(self, dt: float) -> None:
        self.dice.update(dt)


    def draw(self, surface: Surface) -> None:
        surface.fill("#205040")
        self.dice.draw(surface)

