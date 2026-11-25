from utils import *
from core.application import Application
from states.splash import SplashScreen

def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    
    app = Application(
        size=SCREENSIZE,
        title=TITLE,
        fps = FPS
    )

    app.states.push(SplashScreen(app))
    app.run()

if __name__ == "__main__":
    main()