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
        try:
            
            if event.type == pg.KEYDOWN:
                if event.unicode in "23456789":
                    self.dice.roll(int(event.unicode))
                    return
                
                match event.unicode:
                    case "0":
                        self.dice.roll(10)

                    case "1":
                        self.dice.roll(11)

                    case "@":
                        self.dice.roll(12)
                
                    case "$":
                        self.dice.roll(4, True)
                    
                    case "^":
                        self.dice.roll(6, True)
                    
                    case "*":
                        self.dice.roll(8, True)
                    
                    case ")":            
                        self.dice.roll(10, True)
                
                
                match event.key:
                    case pg.K_ESCAPE:
                        self.pause_game()
                    
                    case pg.K_BACKSPACE:
                        self.app.quit()

                    case _:
                        print(event)

            if event.type == pg.MOUSEBUTTONDOWN:
                mpos = event.pos
                for sprite in self.clickable_sprites:
                    if sprite.rect.collidepoint(mpos):
                        return sprite.on_click()
                print(event)


        except RuntimeError as e:
            print(e)

    def update(self, dt: float) -> None:
        self.dice.update(dt)


    def draw(self, surface: Surface) -> None:
        surface.fill("#205040")
        self.dice.draw(surface)

