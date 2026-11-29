from utils import *

logger = logging.getLogger('narration')


@dataclass(frozen=True)
class GameMessage:
    text:str
    category: MessageType


class MessageSystem:
    def __init__(self, max_history: int = 200) -> None:
        self.history: deque[GameMessage] = deque(
            maxlen=max_history
        )


    def post(
        self,
        text: str,
        category: MessageType = MessageType.GENERAL
    ) -> None:
        message = GameMessage(text, category)
        self.history.append(message)

        logger.info("%s", text)


    def clear(self) -> None:
        self.history.clear()


    @property
    def latest(self) -> GameMessage | None:
        return self.history[-1] if self.history else None