from utils import *
from core.state_machine import StateMachine

logger = logging.getLogger(__name__)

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
        self.clock = pg.time.Clock()

        self.running: bool
        self.fps = fps
        self.title = title
        self.states = StateMachine()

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
                
                dt = self.clock.tick(self.fps) / 1000.0
                self.handle_events()
                
                if not self.running or self.states.empty:
                    break

                self.states.update(dt)
                self.draw()

        except KeyboardInterrupt:
            logger.info("Application interrupted by user.")

        except Exception:
            logger.exception("Unhnadled application exception.")
            raise

        finally:
            self.states.clear()
            pg.quit()
            print(f"Thanks for playing {self.title}!!!")

