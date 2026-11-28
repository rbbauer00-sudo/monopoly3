
from pygame.typing import Point, ColorLike, RectLike
from typing import TYPE_CHECKING, Any
from abc import ABC, abstractmethod
from collections.abc import Callable

type DiceResult = tuple[int, int]

type RentList = tuple[int, int, int, int, int, int]

type SeedType = (
    int | float | str | bytes | bytearray | None
)

type PlayerAction = Callable[[], None]