from utils import *
from core import Application, ApplicationState
from game_elements import Dice, Board


class GameState(ApplicationState):
    def __init__(self, app: Application) -> None:
        super().__init__(app)

        self.clickable_sprites = SpriteGroup()
        self.players = SpriteGroup()

        self.board = Board(
            game=self,
            rng = self.app.rng.init_rng
        )
        self.messages = self.board.messages
        
        self.dice = Dice(
            rng=self.app.rng.dice_rng,
            board=self.board,
            size=40,
            pos=(
                SCREENSIZE[0] * 0.75, 
                SCREENSIZE[1] * 0.75,
            ),
            click_grp=self.clickable_sprites,
        )


        self.board.create_players(
            *([None] * 6)
        )

        self.messages.post(
            f"{self.board.current_player} goes first.",
            category=MessageType.TURN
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
                    self.board.current_player.roll_for_turn(val, doubles)

                else:
                    match event.key:
                        case pg.K_ESCAPE:
                            self.pause_game()
                        
                        case pg.K_BACKSPACE:
                            self.app.quit()

                        case _:...

            if event.type == pg.MOUSEBUTTONDOWN:
                mpos = event.pos
                for sprite in self.clickable_sprites:
                    if sprite.rect.collidepoint(mpos):
                        return sprite.on_click()

        except GameRuleViolation as e:
            print(e)


    def update(self, dt_ms: int) -> None:
        self.dice.update(dt_ms)
        self.players.update(dt_ms)


    def draw(self, surface: Surface) -> None:
        surface.fill(BG_COLOR_SCREEN)
        self.board.draw(surface)
        self.players.draw(surface)
        self.dice.draw(surface)

