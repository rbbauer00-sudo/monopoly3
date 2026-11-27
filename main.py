from utils import *
from core import Application
import states

STARTING_STATE = states.GameState

def main() -> None:

    app = Application(
        size=SCREENSIZE,
        title=TITLE,
        fps = FPS
    )

    app.states.push(STARTING_STATE(app))
    app.run()

if __name__ == "__main__":
    main()