from utils import *
logger = logging.getLogger(__name__)
if TYPE_CHECKING:
      from .board import Board
      from .player import Player

class Building:...

class Property:
    def __init__(
        self, 
        board: Board,
        index: int,
        property_data: dict[str, Any],
        prop_width: float,
        prop_height: float,
        topleft: Point,
    ) -> None:
            
        self.board = board
        self._index: int = index
        self._owner: Player | None = None
        
        self._is_mortgaged: bool = False
        self.card_multiplier: int = 1
    
        self.buildings: list[Building] = []
        
        # Unpack property data
        self._name: str = property_data["name"]
        self._property_type: PropertyType = (
            property_data["property_type"]
        )
        self._color_group: ColorGroup | None = (
            property_data["color_group"]
        )
        self._purchase_price: int | None = (
            property_data["purchase_price"]
        )
        self._rent_values: RentList | None = (
            property_data["rent_values"]
        )
        
        # Render Image
        self.image: pg.Surface = self._render_image(
            prop_width=prop_width, 
            prop_height=prop_height,
        )
        self.rect = self.image.get_frect(
            topleft=topleft
        )

        self.landing_positions = (
            self._generate_landing_positons()
        )


    @property
    def index(self) -> int:
        return self._index


    @property
    def name(self) -> str:
        return self._name


    @property
    def num_buildings(self) -> int:
        return len(self.buildings)


    @property
    def visiting_players(self) -> list[Player]:
        return [
            player for player in self.board.players
            if player.location_idx == self.index
        ]


    def landing_action(self, player: Player) -> PlayerAction:
        #TODO: build specific landing actions based on PropertyType
        match self._property_type:
            case PropertyType.JAIL:
                if self.index == 40:
                    return self.dummy_jail_action(player)
                return self.dummy_action(player)

            case _:
                return self.dummy_action(player)

    def dummy_jail_action(self, player: Player) -> PlayerAction:
        def dummy_jail_action() -> None:...
        return dummy_jail_action


    def dummy_action(self, player: Player) -> PlayerAction:
        def dummy_landing_action() -> None:
            if player.rolled_doubles_count < 1:
                self.board.cycle_current_player()

        return dummy_landing_action

    def get_landing_position(
        self, 
        player: Player,
    ) -> Vector:

        occupied = {
            _player.landing_slot
            for _player in self.visiting_players
            if (
                _player is not player 
                and _player.landing_slot is not None
            )
        }

        available = [
            index for index in range(MAX_PLAYERS)
            if index not in occupied
        ]

        if not available:
            raise RuntimeError(
                "No available landing positions."
            )

        if self.index != 10 and 0 in available:
            slot = 0
        
        else:
            slot = random.choice(available)

        player.set_landing_slot(slot)
    

        return (
            Vector(self.landing_positions[slot]) 
            + self.board.offset
        )


    def _generate_landing_positons(
        self,
        spacing: float = 0.65
    ) -> list[Point]:

        rect = self.rect

        area = pg.FRect(
            rect.left + PLAYER_SIZE / 2 + PROP_MARGIN,
            rect.top + PLAYER_SIZE + PROP_MARGIN,
            rect.width - PLAYER_SIZE - 2 * PROP_MARGIN,
            rect.height - PLAYER_SIZE - 2 * PROP_MARGIN,
        )

        if area.width <= 0 or area.height <= 0:
            raise ValueError(
                "Property too small for player placement."
            )

        assert self.rect.contains(area)

        positions: list[Point] = []

        # Just Visiting:
        if self.index == 10:
            # Five positions along bottom
            for i in range(5):
                x = rect.left + (i + 0.5) * rect.width / 5
                y = rect.bottom - PROP_MARGIN

                positions.append((
                    x + random.uniform(
                        -JV_WIDTH * 0.1, 
                        JV_WIDTH * 0.1
                    ),
                    y - random.uniform(
                        0, 
                        JV_WIDTH * 0.2
                    ),
                ))

            # Three positions along left side 
            for i in range(3):
                x = rect.left + JV_WIDTH / 2

                usable_top = (
                    rect.top 
                    + PLAYER_SIZE 
                    + PROP_MARGIN
                )
                
                usable_bottom = rect.bottom - JV_WIDTH

                y = usable_top + (i + 0.5) * (
                    usable_bottom - usable_top
                ) /3

                positions.append((
                    x + random.uniform(
                        -JV_WIDTH * 0.1, 
                        JV_WIDTH * 0.1,
                    ),
                    y + random.uniform(
                        -JV_WIDTH * 0.1, 
                        JV_WIDTH * 0.1,
                    ),
                ))

            random.shuffle(positions)
            return positions

        # All other spaces:
        total_area = area.width * area.height
        min_dist_squared = (
            (total_area / MAX_PLAYERS) 
            * spacing ** 2
        )

        while len(positions) < MAX_PLAYERS:
            for _ in range(200):

                candidate = (
                    random.uniform(area.left, area.right),
                    random.uniform(area.top, area.bottom),
                )
                
                if all(
                    (candidate[0] - pos[0]) ** 2
                    + (candidate[1] - pos[1]) ** 2
                    >= min_dist_squared
                    for pos in positions
                ):                
                    positions.append(candidate)
                    break

            else:
                # relax spacing if region is crowded
                min_dist_squared *= 0.85 ** 2


        center = rect.center

        nearest = min(
            range(len(positions)),
            key=lambda i: (
                (positions[i][0] - center[0]) ** 2
                + (positions[i][1] - center[1]) ** 2
            ),
        )

        # Swap pos nearest center to be at index 0
        positions[0], positions[nearest] = (
            positions[nearest], positions[0]
        )

        assert all(
            self.rect.collidepoint(pos)
            for pos in positions
        ), (
            "Generated landing point outside "
            "property rectangle."
            )

        return positions


    def _render_image(
        self, 
        prop_width: float, 
        prop_height: float,
    ) -> pg.Surface:
        
        w,h = (
            (prop_height, prop_height)
            if self.index % 10 == 0
            else (prop_width, prop_height)
        )
        
        image = pg.surface.Surface(
            size=(w,h), 
            flags=pg.SRCALPHA,
        )
        rect = image.get_frect()
        
        color = (
            "light grey" 
            if self.index < 40 
            else "grey"
        )
        image.fill(color)
        
        pg.draw.rect(
            surface=image, 
            color='black', 
            rect=rect,
            width=2,
        )

        # Render text
        text_surf = BOARD_FONT.render(
            text=self.name, 
            antialias=True, 
            color='black', 
            wraplength=int(w),
        )

        text_rect = text_surf.get_frect(
            midtop=(rect.midtop + Vector(0,10))
        )
        
        if self.index == 10:
            text_rect.bottom = (
                rect.bottom 
                - JV_WIDTH // 2
            )
        
        image.blit(text_surf, text_rect)

        angle = (
            -90 if 10 < self.index < 20
            else 180 if 20 < self.index < 30
            else 90 if 30 < self.index < 40
            else 0
        )
        
        image = pg.transform.rotate(image, angle)
        
        return image


    def __str__(self) -> str:
        return self.name