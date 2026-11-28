from utils import *
from .state_machine import StateMachine

class Application:
    def __init__(
        self,
        size: tuple[int, int],
        title: str,
        fps: int,
    ) -> None:
        
        pg.init()
        pg.display.set_caption(title)

        self.screen = pg.display.set_mode(size)
        self.clock = Clock()

        self.rng = GameRNG(RNG_SEED)

        self.running: bool
        self.fps = fps
        self.title = title
        self.states = StateMachine()

        print(f"\n Starting {TITLE}...")
        print(f"\n RNG Seed: {self.rng.master_seed}")


    def quit(self):
        self.running = False
        

    def handle_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return self.quit()
            self.states.handle_event(event)


    def draw(self) -> None:
        self.screen.fill("black")
        self.states.draw(self.screen)
        pg.display.flip()


    def run(self):
        self.running = True
        
        try:
                
            while self.running:
                
                dt_ms = self.clock.tick(self.fps)
                self.handle_events()
                
                if not self.running or self.states.empty:
                    break

                self.states.update(dt_ms)
                self.draw()



        finally:
            self.states.clear()
            pg.quit()
            print(f"Thanks for playing {self.title}!!!")

