import random
from secrets import randbits
from .type_checking import SeedType

from .constants import RNG_SEED

__all__ = ["GameRNG", "SeedType", "random"]




class GameRNG:
    def __init__(
        self,
        seed: SeedType = None
    ) -> None:

        self._master_seed = (
            randbits(64) 
            if seed is None 
            else seed
        )

        self._streams: dict[str, random.Random] = {}

        self.init_rng = self.get_stream("init_rng")
        self.dice_rng = self.get_stream("dice")


    @property
    def master_seed(self) -> SeedType:
        return self._master_seed


    def _subseed(self, name: str) -> str:
        return f"{self.master_seed!r}:{name}"


    def get_stream(self, name: str) -> random.Random:
        """Return an existing stream or create a new one."""

        if name not in self._streams:
            self._streams[name] = random.Random(
                self._subseed(name)
            )

        return self._streams[name]

    def reset(self, seed: SeedType):
        if seed is not None:
            self.master_seed = seed

        for name, rng in self._streams.items():
            rng.seed(self._subseed(name))
            

    def get_ai_stream(self, player_id: int) -> random.Random:
        """return a dedicated RNG for a computer player."""
        return self.get_stream(f"ai:{player_id}")
