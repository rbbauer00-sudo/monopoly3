from utils import *
from core import Application, ApplicationState
from game_elements import Dice, Board


class GameState(ApplicationState):
    def __init__(self, app: Application) -> None:
        super().__init__(app)

        self.clickable_sprites = SpriteGroup()
        self.players = SpriteGroup()

        self.board = Board(game=self)
        self.board.create_players()

        self.dice = Dice(
            app=self.app,
            size=40,
            pos=(
                SCREENSIZE[0] * 0.75, 
                SCREENSIZE[1] * 0.75,
            ),
            click_grp=self.clickable_sprites,
        )

        self.board.create_players(
            "Bill",
            "Dale",
            "Hank",
            "Boohmauer",
            "Peggy",
            "Bobby",
            "Luanne",
            "Joseph",
        )


    def pause_game(self) -> None:
        from states.popup_menu import PopUpMenu
        self.app.states.push(PopUpMenu(self.app))


    def handle_event(self, event: Event) -> None:
        try:
            
            if event.type == pg.KEYDOWN:
                if event.key in range(48,58):
                    doubles = (
                        event.mod & pg.KMOD_SHIFT
                    )
                    val = (event.key - 50) % 10 + 2
                    if val == 2 and doubles:
                        val = 12
                    self.dice.roll(val, doubles)

                else:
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

        except GameRuleViolation as e:
            print(e)


    def update(self, dt: float) -> None:
        self.dice.update(dt)
        self.players.update(dt)


    def draw(self, surface: Surface) -> None:
        surface.fill(BG_COLOR_SCREEN)
        self.board.draw(surface)
        self.players.draw(surface)
        self.dice.draw(surface)

