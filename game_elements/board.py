from utils import *
from core import MessageSystem
from data import PROPERTY_DATA
logger = logging.getLogger(__name__)

from .property import Property
from .player import Player


if TYPE_CHECKING:
    from states import GameState

class Board(Sprite):
    def __init__(
        self,
        game: GameState,
        rng: random.Random,
    ) -> None:
        super().__init__()

        self.game = game
        self.rng = rng
        self.messages = MessageSystem()
        
        self.players: list[Player] = []
        self.offset = Vector(BOARD_OFFSET)
        size = (
            pg.display.get_window_size()[1] 
            - self.offset.y * 2
        )

        self.image: Surface = (
            self._render_image(size=(size,size))
        )
        self.rect: FRect = (
            self.image.get_frect(topleft=self.offset)
        )
        
        self.buildings = pg.sprite.Group()
        self._properties = self._render_properties(
            side_length=int(size),
        )


    @property
    def properties(self) -> tuple[Property, ...]:
        return self._properties


    def draw(self, surface: Surface):
        surface.blit(self.image, self.rect)
        self.buildings.draw(surface)


    def create_players(self, *names: str | None) -> None:
        for name in names:
            self._add_player(name)

        choose = self.rng.choice
        self.current_player = choose(self.players)


    def _add_player(
        self, 
        name: str| None = None,
    ) -> None:
        
        index = len(self.players)
        
        if index >= MAX_PLAYERS:
            raise(
                MaxPlayersExceeded(
                    "Maximum players exceeded."
                )
            )
        
        color =( 
            "#FF6B6B",
            "#FFA94D",
            "#FFE066",
            "#69DB7C",
            "#66D9E8",
            "#74A9FF",
            "#B197FC",
            "#F783D0",
        )[index % MAX_PLAYERS]
        
        if name is None:
            name = f"Player {index}"

        player = Player(
            board=self,
            player_grp=self.game.players
            )

        player.reset(
            name=name,
            index=index,
            color=color,
        )
        
        self.players.append(player)


    #TODO: def reset(self, seed: SeedType) -> None:


    def cycle_current_player(self) -> Player:
        current_idx = self.players.index(self.current_player)
        num_players = len(self.players)


        for offset in range(1, num_players + 1):
            index = (current_idx + offset) % num_players
            player = self.players[index]

            if not player.is_bankrupt:
                self.current_player = player
                
                self.messages.post(
                    f"It is {self.current_player}'s turn.", 
                    category=MessageType.TURN
                )
                
                return player

        raise RuntimeError(
            "Active player not found."
        )


    def _render_properties(
        self, 
        side_length: int,
    ) -> tuple[Property, ...]:
        
        properties = []

        # Generate list of pixel offsets
        PROPERTY_WIDTH = (side_length - 2 * PROPERTY_HEIGHT) / 9
        pixel_offsets: list[float] = [
            PROPERTY_HEIGHT + p * PROPERTY_WIDTH
            for p in range(10)
        ]
        pixel_offsets.insert(0, 0.0)
        pixel_offsets.append(float(side_length))


        # Create Property Objects
        for i, property_data in enumerate(PROPERTY_DATA):

            # Get pixel position from pixel offset list
            x, y = property_data["grid_pos"]
            x = pixel_offsets[x]
            y = pixel_offsets[y]

            width, height = (
                (PROPERTY_WIDTH, PROPERTY_HEIGHT)
                if i < 40
                else (
                    PROPERTY_WIDTH - JV_WIDTH, 
                    PROPERTY_HEIGHT - JV_WIDTH,
                ) 
            )

            if i == 40:
                x += JV_WIDTH

            prop = Property(
                board=self,
                index=i,
                property_data=property_data,
                prop_width=width,
                prop_height=height,
                topleft=(x, y),
            )

            # TODO: Remove this blit function when _render_image() is final
            self.image.blit(prop.image, prop.rect)

            properties.append(prop)

        return tuple(properties)


    def _render_image(self, size: Point) -> Surface:
        # TODO: finalize rendering of board image
        image = pg.surface.Surface(size=size)
        image.fill(BG_COLOR_BOARD)
        return image


