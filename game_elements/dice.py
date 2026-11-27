from utils import *
if TYPE_CHECKING:
    from core import Application

class Die(Sprite):
    def __init__(
            self, 
            size: int,
            pos: Point,
            start_val: int,
            dice_grp: Dice,
            click_grp: AbstractGroup,
    ) -> None:
        super().__init__(click_grp)

        self.dice = dice_grp

        self._value: int = start_val
        self.images = self._render_images(size=size)
        self.image = self.images[self._value]
        self.rect = self.image.get_frect(center=pos)

        # animation
        self.roll_timer: float
        self.frame_timer: float
        self._status: DiceStatus = DiceStatus.READY


    @property
    def status(self) -> DiceStatus:
        return self._status


    @property
    def value(self) -> int:
        return self._value


    def on_click(self) -> None:
        self.dice.roll()


    def roll(self, value: int) -> None:
        if self.status is not DiceStatus.READY:
            raise RuntimeError(
                "Die.roll() called while die "
                f"is {self.status.value}."
            )
        
        if not 1 <= value <= 6:
            raise ValueError(
                f"Invalid die value: {value}."
            )
        
        self._value = value
        self._status = DiceStatus.ROLLING
        self.roll_timer = 0.0
        self.frame_timer = 0.0
        self.spf = 1/24


    def update(self, dt: float) -> None:
        match self.status:
            case DiceStatus.READY:
                return

            case DiceStatus.ROLLING:
                #TODO: Formalize die rolling behavior
                self.frame_timer += dt
                self.roll_timer += dt
                
                if self.roll_timer >= 1.0:
                    self.image = self.images[self.value]
                    self._status = DiceStatus.READY
                    return

                if self.frame_timer >= self.spf:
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
        app: Application,
        size: int,
        pos: Point,
        click_grp: AbstractGroup,
    ) -> None:

        offset = Vector(size * 0.6, 0)
        self.rng = app.rng.dice
        
        self.die1 = Die(
            size=size, 
            pos=pos - offset,
            start_val=self.rng.randint(1,6),
            dice_grp=self,
            click_grp=click_grp
        )

        self.die2 = Die(
            size=size, 
            pos=pos + offset,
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
    def status(self) -> DiceStatus:
        return DiceStatus.ROLLING if any(
            die.status is not DiceStatus.READY
            for die in (self.die1, self.die2)
        ) else DiceStatus.READY


    def roll(
        self, 
        force_val: int | None = None,
        force_double: bool = False,
    ) -> DiceResult:
        
        if self.status is not DiceStatus.READY:
            raise RuntimeError(
                "Dice.roll() called when dice are "
                f"{self.status.value}."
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
                force_val // 2 if force_double
                else min(6, force_val - 1))
        )

        d2 = (
            rand2 if force_val is None
            else force_val - d1
        )


        self.die1.roll(d1)
        self.die2.roll(d2)

        return (d1,d2)
