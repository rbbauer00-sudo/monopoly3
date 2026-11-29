from utils import *
from core import Application
import states

logger = logging.getLogger(__name__)


STARTING_STATE = states.GameState

def main() -> None:

    configure_logging()
    logger.debug("[%s] Initialized.", TITLE)
    logger.info("Starting %s...", TITLE)


    app = Application(
        size=SCREENSIZE,
        title=TITLE,
        fps = FPS
    )

    app.states.push(STARTING_STATE(app))
    app.run()
    logger.debug("---GAME END---")

if __name__ == "__main__":
    main()