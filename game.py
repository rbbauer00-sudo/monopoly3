from utils import *

class Game:
    def __init__(self):
        pg.init()
        pg.display.set_caption(TITLE)

        self.screen = pg.display.set_mode(SCREENSIZE)
        self.clock = pg.time.Clock()

        self.running: bool

    def handle_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False


    def update(self, dt: float):...

    def draw(self, screen: pg.Surface):
        screen.fill(BG_COLOR)
    
    def run(self):
        self.running = True

        while self.running:
            dt = self.clock.tick(FPS)
            self.handle_events()
            self.update(dt)
            self.draw(self.screen)
            pg.display.update()

        print("Thanks for Playing!!!")
        pg.quit()
        sys.exit()