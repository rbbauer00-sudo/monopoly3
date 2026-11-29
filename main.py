from utils import *
from core import Application
import states

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)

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