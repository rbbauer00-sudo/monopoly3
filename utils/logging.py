import logging
import sys
from types import TracebackType

__all__ = ["logging", "configure_logging"]

class ColorFormatter(logging.Formatter):

    LEVEL_COLORS = {
        logging.DEBUG:    "\033[90m",    # Gray
        logging.INFO:     "\033[32m",    # Green
        logging.WARNING:  "\033[33m",    # Yellow
        logging.ERROR:    "\033[31m",    # Red
        logging.CRITICAL: "\033[1;31m",  # Bold red
    }

    LOGGER_COLORS = {
        "narration": "\033[96m",         # Bright cyan
    }

    RESET = "\033[0m"

    def format(self, record: logging.LogRecord) -> str:
        color = self.LEVEL_COLORS.get(record.levelno, "")

        if record.levelno == logging.INFO:
            color = self.LOGGER_COLORS.get(record.name, color)
            message = record.getMessage()
        else:
            message = super().format(record)

        return f"{color}{message}{self.RESET}"


def log_uncaught_exception(
        exc_type: type[BaseException],
        exc_value: BaseException,
        exc_traceback: TracebackType | None,
) -> None:

    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(
            exc_type,
            exc_value,
            exc_traceback,
        )
        return

    logging.getLogger("exception").critical(
        "Unhandled exception",
        exc_info=(exc_type, exc_value, exc_traceback),
    )


def configure_logging(
    *,
    console_level: int = logging.INFO,
    file_level: int = logging.DEBUG,
    colored: bool = True,
    log_file: str = "game.log"
) -> None:

    formatter_cls = (
        ColorFormatter if colored else logging.Formatter
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(
        formatter_cls(
            fmt="[%(levelname)-8s] %(message)s",
    ))

    file_handler = logging.FileHandler(
        log_file,
        mode='w',
        encoding="utf-8",
    )
    file_handler.setLevel(file_level)
    file_handler.setFormatter(
        logging.Formatter(
            fmt = (
                #"%(asctime)s.%(msecs)03d "
                "[%(levelname)-8s] "
                "%(name)s.%(funcName)s:%(lineno)d | "
                "%(message)s"
            ),
            datefmt = "%H:%M:%S"
    ))

    logging.basicConfig(
        level=min(console_level,file_level),
        handlers=[
            console_handler,
            file_handler,
        ],
        force=True,
    )       

    sys.excepthook = log_uncaught_exception