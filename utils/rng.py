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

        self.master_seed = (
            randbits(64) 
            if seed is None 
            else seed
        )

        self._streams: dict[str, random.Random] = {}

        self.dice = self.get_stream("dice")
        self.chance = self.get_stream("chance")
        self.community_chest = self.get_stream("community_chest")

        print(f"RNG master seed: {self.master_seed!r}")


    def get_stream(self, name: str) -> random.Random:
        """Return an existing stream or create a new one."""

        if name not in self._streams:
            subseed = f"{self.master_seed!r}:{name}"
            self._streams[name] = random.Random(subseed)

        return self._streams[name]


    def get_ai_stream(self, player_id: int) -> random.Random:
        """return a dedicated RNG for a computer player."""
        return self.get_stream(f"ai:{player_id}")
