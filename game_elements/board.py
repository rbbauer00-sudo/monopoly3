from utils import *
from .property import Property
if TYPE_CHECKING:
    from states import GameState

class Board(Sprite):
    def __init__(
        self,
        game: GameState,
    ) -> None:
        super().__init__()

        self.game = game
        self.offset = Vector(BOARD_OFFSET)

        _, h = pg.display.get_window_size()
        _, y_offset = self.offset
        size = h - y_offset * 2

        self.image: Surface = (
            self._render_image(
                size=(size,size),
        ))
        
        self.rect: FRect = (
            self.image.get_frect(
                topleft = BOARD_OFFSET,
        ))

        self._properties = (
            self._render_properties(
                side_length = int(size),
        ))

        self.buildings = SpriteGroup()


    @property
    def properties(self) -> tuple[Property, ...]:
        return self._properties


    def draw(self, surface: Surface) -> None:
        surface.blit(
            self.image,
            self.rect,
        )
        self.buildings.draw(surface)


    def _render_properties(
        self, 
        side_length: int,
    ) -> tuple[Property, ...]:

        properties = []

        # Generate list of pixel offsets
        prop_height = PROPERTY_HEIGHT
        prop_width = (
            (side_length - 2 * prop_height) / 9
        )
        pixel_offsets: list[float] = [
            prop_height + p * prop_width
            for p in range(10)
        ]
        pixel_offsets.insert(0, 0.0)
        pixel_offsets.append(float(side_length))

        # Create property objects
        data = PROPERTY_DATA
        for i, prop_data in enumerate(data):

            # Get pixel pos from pixel offset list
            x,y = prop_data["grid_pos"]
            x = pixel_offsets[x]
            y = pixel_offsets[y]

            # Make "In Jail" smaller
            width, height = (
                (prop_width, prop_height)
                if i < 40
                else (
                    prop_width - JV_WIDTH,
                    prop_height - JV_WIDTH,
                )
            )

            # Offset "In Jail" to the right
            if i == 40:
                x += JV_WIDTH

            prop = Property(
                board=self,
                index=i,
                property_data=prop_data,
                prop_width=width,
                prop_height=height,
                topleft=(x, y),
            )

            #TODO: Formalize prop image rendering
            self.image.blit(prop.image, prop.rect)

            properties.append(prop)

        return tuple(properties)


    def _render_image(self, size: Point) -> Surface:
        #TODO: formalize rendering of board image
        image = pg.surface.Surface(size=size)
        image.fill(BG_COLOR_BOARD)
        return image