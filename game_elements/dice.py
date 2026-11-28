from utils import *
if TYPE_CHECKING:
    from core import Application
    from .board import Board

class Die(Sprite):
    def __init__(
            self, 
            size: int,
            pos: Point,
            board: Board,
            start_val: int,
            dice_grp: Dice,
            click_grp: AbstractGroup,
    ) -> None:
        super().__init__(click_grp)

        self.dice = dice_grp
        self.board = board

        self._value: int = start_val
        self.images = self._render_images(size=size)
        self.image = self.images[self._value]
        self.rect = self.image.get_frect(center=pos)

        # animation
        self.roll_timer: float
        self.frame_timer: float
        self._state: DiceState = DiceState.READY


    @property
    def state(self) -> DiceState:
        return self._state


    @property
    def value(self) -> int:
        return self._value


    def on_click(self) -> None:
        player = self.board.current_player
        player.roll_for_turn()


    def roll(self, value: int) -> None:
        if self.state is not DiceState.READY:
            raise NotReadyError(
                "Die.roll() called while die "
                f"is {self.state.value}."
            )
        
        if not 1 <= value <= 6:
            raise ValueError(
                f"Invalid die value: {value}."
            )
        
        self._value = value
        self._state = DiceState.ROLLING
        self.roll_timer = 0.0
        self.frame_timer = 0.0
        self.mspf = 1000 / 24


    def update(self, dt_ms) -> None:
        match self.state:
            case DiceState.READY:
                return

            case DiceState.ROLLING:
                #TODO: Formalize die rolling behavior
                self.frame_timer += dt_ms
                self.roll_timer += dt_ms
                
                if self.roll_timer >= 750:
                    self.image = self.images[self.value]
                    self._state = DiceState.READY
                    return

                if self.frame_timer >= self.mspf:
                    value = random.randint(1,6)
                    self.image = self.images[value]
                    self.frame_timer = 0.0
    
    
    def _render_images(self, size: int) -> dict[int, Surface]:
        #TODO: Dice animation
        images = {}
        font = SysFont(None, 28, bold=True)
        for i in range(1,7):
            image = Surface(size=(size, size))
            rect = image.get_frect()
            image.fill('red')
            text = font.render(str(i), True, 'white')
            text_rect = text.get_frect(center=rect.center)
            image.blit(text, text_rect)
            images[i] = image
        return images


                
class Dice(SpriteGroup):
    def __init__(
        self, 
        board: Board,
        rng: random.Random,
        size: int,
        pos: Point,
        click_grp: AbstractGroup,
    ) -> None:

        offset = Vector(size * 0.6, 0)
        self.board = board
        self.rng = rng
        
        self.die1 = Die(
            size=size, 
            pos=pos - offset,
            board=self.board,
            start_val=self.rng.randint(1,6),
            dice_grp=self,
            click_grp=click_grp
        )

        self.die2 = Die(
            size=size, 
            pos=pos + offset,
            board=self.board,
            start_val=self.rng.randint(1,6),
            dice_grp=self,
            click_grp=click_grp,
        )

        super().__init__(self.die1, self.die2)

 
    @property
    def value(self) -> int:
        return self.die1.value + self.die2.value


    @property
    def is_doubles(self) -> bool:
        return self.die1.value == self.die2.value


    @property
    def state(self) -> DiceState:
        return DiceState.ROLLING if any(
            die.state is not DiceState.READY
            for die in (self.die1, self.die2)
        ) else DiceState.READY


    def roll(
        self, 
        force_val: int | None = None,
        force_doubles: bool = False,
    ) -> DiceResult:
        
        if self.state is not DiceState.READY:
            raise NotReadyError(
                "Dice.roll() called when dice are "
                f"{self.state.value}."
            )
        
        if (
            force_val is not None 
            and not 2 <= force_val <= 12
        ):
            raise ValueError(
                f"Invalid forced roll value: {force_val}"
            )

        # Burn 2 RNG values even if force val given
        rand1 = self.rng.randint(1,6)
        rand2 = self.rng.randint(1,6)

        d1 = (
            rand1 if force_val is None
            else(
                force_val // 2 if force_doubles
                else min(6, force_val - 1))
        )

        d2 = (
            rand2 if force_val is None
            else force_val - d1
        )


        self.die1.roll(d1)
        self.die2.roll(d2)

        return (d1,d2)
