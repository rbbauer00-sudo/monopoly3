from utils import *
if TYPE_CHECKING:
    from .board import Board
    from .player import Player

class Building(Sprite):
    def __init__(self):...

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
        self._index = index
        self._owner: Player | None = None
        self._is_mortgaged: bool = False
        self.card_multiplier: int = 1

        self._buildings: list[Building] = []

        # Unpack property data
        self._name: str = (
            property_data["name"]
        )
        self._property_type: PropertyType = (
            property_data["property_type"]
        )
        self._color_group: ColorGroup | None = (
            property_data["color_group"]
        )
        self._purchase_price: int | None = (
            property_data["purchase_price"]
        )
        self._rent_values: rent_list | None = (
            property_data["rent_values"]
        )

        # Render image
        self.image: Surface = self._render_image(
            prop_width=prop_width,
            prop_height=prop_height,
        )

        self.rect: FRect = self.image.get_frect(
            topleft=topleft
        )

        self.landing_positions = (
            self._generate_landing_positions()
        )

    @property
    def name(self) -> str:
        return self._name

    @property
    def num_buildings(self) -> int:
        return len(self._buildings)

    @property
    def visiting_players(self) -> list[Player]:
        players = self.board.game.players
        return [
            player for player in players
            if player.location_idx == self.index
        ]

    @property
    def index(self) -> int:
        return self._index

    @property
    def property_type(self) -> PropertyType:
        return self._property_type

    @property
    def color_group(self) -> ColorGroup | None:
        return self._color_group

    @property
    def purchase_price(self) -> int | None:
        return self._purchase_price

    @property
    def mortgage_value(self) -> int | None:
        if self.purchase_price is not None:
            return self.purchase_price // 2

    @property
    def rent_values(self) -> rent_list | None:
        return self._rent_values

    @property
    def owner(self) -> Player | None:
        return self._owner

    @property
    def is_mortgaged(self) -> bool:
        return self._is_mortgaged

    @property
    def house_price(self) -> int | None:
        if self.color_group is not None:
            return HOUSE_PRICES[self.color_group]

    @property
    def mortgage_payoff(self) -> int | None:
        if self.mortgage_value is not None:
            return int(self.mortgage_value * 1.1)

    def _generate_landing_positions(
        self,
        spacing: float = 0.65
    ) -> list[Point]:

        rect = self.rect

        size = PLAYER_SIZE
        margin = PROP_MARGIN

        area = pg.FRect(
            rect.left + size / 2 + margin,
            rect.top + size + margin,
            rect.width - size - 2 * margin,
            rect.height - size - 2 * margin,
        )

        if area.width <= 0 or area.height <= 0:
            raise ValueError(
                "Property too small for "
                "player placement."
            )

        assert self.rect.contains(area)

        positions: list[Point] = []

        # Just Visiting:
        if self.index == 10:
            # Five positions along bottom
            for i in range(5):
                x = (
                    rect.left + (i + 0.5) 
                    * rect.width / 5
                )
                
                y = rect.bottom - margin

                positions.append((
                    x + uniform(
                        -JV_WIDTH * 0.1, 
                        JV_WIDTH * 0.1,
                    ),
                    y - uniform(
                        0, 
                        JV_WIDTH * 0.2,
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
                
                usable_bottom = (
                    rect.bottom 
                    - JV_WIDTH
                )

                y = usable_top + (i + 0.5) * (
                    usable_bottom - usable_top
                ) /3

                positions.append((
                    x + uniform(
                        -JV_WIDTH * 0.1, 
                        JV_WIDTH * 0.1,
                    ),
                    y + uniform(
                        -JV_WIDTH * 0.1, 
                        JV_WIDTH * 0.1
                    ),
                ))

            shuffle(positions)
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
                    uniform(area.left, area.right),
                    uniform(area.top, area.bottom),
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
        
        # Corner properties are square
        w,h = (
            (prop_height, prop_height)
            if self.index % 10 == 0
            else (prop_width, prop_height)
        )

        # Render image
        color = (
            "light grey" 
            if self.index < 40 
            else "grey"
        )

        image = pg.surface.Surface(
            size=(w,h), flags=pg.SRCALPHA,
        )
        
        image.fill(color)
        
        rect = image.get_frect()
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
            midtop=(
                rect.midtop + Vector(0,10)
        ))

        if self.index == 10:
            text_rect.bottom = (
                rect.bottom - JV_WIDTH // 2
        )
        
        image.blit(text_surf, text_rect)

        # Rotate side and top spaces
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