from utils import *
if TYPE_CHECKING:
        from .board import Board
        from .property import Property
        class Card:...


class Player(Sprite):
    def __init__(
            self, 
            board: Board,
            player_grp: SpriteGroup,
        ) -> None:
            
            super().__init__(player_grp)
            self._board = board
            self.dice = board.game.dice
    
            # Player Data
            self._name: str = ""
            self._money: int = 0
            self._index: int = 0
            self.debt: int = 0
            self.goojf_cards: list[Card] = []
            self.rolled_doubles_count: int = 0
            self.jail_release_attempts: int = 0
            self._is_bankrupt: bool = False
    
            # Movement and position
            self._location_idx: int = 0
            self._landing_slot: int | None = None
            self._waypoints: list[Point] = []
            self._pos: Vector
            self._start_pos: Vector
            self._target_pos: Vector
            self._move_speed: float
            self._duration_ms: float
            self._elapsed_ms: float

            # State management
            self._state = PlayerState.READY
            self._next_action: PlayerAction | None = None
    
            # Image
            self.image = Surface((1,1), pg.SRCALPHA)
            self.rect = FRect(0,0,1,1)


    def reset(self, name:str , index, color) -> None:
        self._waypoints.clear()
        self.set_state(PlayerState.READY)
        self._money = STARTING_MONEY
        self._name = name
        self._index = index
        self._color = color
        prop = self.location
        self._pos = prop.get_landing_position(
            player=self,
        )
        self.image = self._render_image()
        self.rect: FRect = self.image.get_frect(
            midbottom=self._pos
        )


    @property
    def landing_slot(self) -> int | None:
        return self._landing_slot


    @property
    def board(self) -> Board:
        return self._board


    @property
    def index(self) -> int:
        return self._index


    @property
    def location_idx(self) -> int:
        return self._location_idx


    @property
    def location(self) -> Property:
        return self._board.properties[
            self._location_idx
        ]


    @property
    def name(self) -> str:
        return self._name


    @property
    def money(self) -> int:
        return self._money


    @property
    def is_bankrupt(self) -> bool:
        return self._is_bankrupt


    @property
    def is_in_jail(self) -> bool:
        return self.location_idx == 40


    @property
    def state(self) -> PlayerState:
        return self._state


    def set_landing_slot(self, slot: int | None) -> None:
        self._landing_slot = slot


    def set_state(
        self, 
        state: PlayerState,
        next_action: PlayerAction | None = None,
    ) -> None:
        
        if not isinstance(state, PlayerState):
            raise TypeError(
                f"Unexpected status type: {type(state)}."
            )
        
        self._state = state
        self._next_action = next_action


    def roll_for_turn(
        self, 
        force_val: int | None = None, 
        force_doubles: bool = False,
    ) -> None:
        
        if self.state is not PlayerState.READY:
            raise NotReadyError(
                f"Player.roll_for_turn() called while "
                f"{self} is {self.state.value}."
            ) 
        
        d1, d2 = self.dice.roll(
            force_val=force_val, 
            force_doubles=force_doubles,
        )

        roll_action = (
            self._roll_for_jail_release 
            if self.is_in_jail 
            else self._roll_to_advance
        )

        roll_action(d1, d2)

    def _roll_to_advance(
            self, 
            d1: int,
            d2: int,
        ) -> None:
        
        if self.is_in_jail:
            raise RuntimeError(
                "Player._roll_for_turn() called "
                f"while {self} is in jail."
            )

        num_spaces = d1 + d2
        print(f"{self} rolled {num_spaces}.")

        if d1 == d2:
            self.rolled_doubles_count += 1
            print(f"DOUBLES!!! ({self.rolled_doubles_count})")
        
        else:
            self.rolled_doubles_count = 0

        if self.rolled_doubles_count >= 3:
            self.go_to_jail()
            return

        def action() -> None:
            self.advance(num_spaces)

        self.set_state(
            PlayerState.WAITING, 
            next_action = action,
        )


    def _roll_for_jail_release(
        self, 
        d1: int, 
        d2:int,
    ) -> None:
        
        if not self.is_in_jail:
            raise RuntimeError(
                "Player._roll_for_jail_release() called "
                f"while {self} is not in jail."
            )

        print(f"{self} rolled to get out of jail.")
        num_spaces = d1 + d2
        doubles = d1 == d2
        
        if doubles:
            print("DOUBLES!!!")
            self._release_from_jail()
            self.advance(num_spaces)
            return
        
        self.jail_release_attempts += 1
        if self.jail_release_attempts >= 3:
            #TODO: pay $50 or use GOOJF card.
            pass


    def _release_from_jail(self) -> None:
        if not self.is_in_jail:
            raise RuntimeError(
                "Player.release_from_jail() called "
                f"while {self} is not in jail."
            )
        self._location_idx = 10
        self.jail_release_attempts = 0
        print(f"{self} was released from jail.")


    def go_to_jail(self) -> None:
        
        if self.is_in_jail:
            raise RuntimeError(
                "Player.go_to_jail() called while "
                f"{self} is in jail."
            )

        if self.state is not PlayerState.READY:
            raise RuntimeError(
                "Player.go_to_jail() called while "
                f"player is {self.state.value}."
            )

        jail = self.board.properties[40]
        
        destination = (
            jail.get_landing_position(self)
        )

        self.rolled_doubles_count = 0
        self._location_idx = 40

        print(f"{self} was sent to jail!")
        self._move_to(
            destination=destination,
            next_action=jail.landing_action(self)
        )
        

    def advance(
        self, 
        num_spaces: int,
    ) -> None:

        if self.state is not PlayerState.READY:
            raise NotReadyError(
                "Player.advance() called while "
                f"{self} is {self.state.value}."
            )

        if self.is_in_jail:
            raise RuntimeError(
                "Player.advance() called while player"
                f"{self.index} is in jail."
            )

        if num_spaces == 0:
            raise ValueError(
                f"Invalid num_spaces: 0"
            )
        
        start_idx = self.location_idx 
        end_idx = start_idx + num_spaces

        #TODO: Sync pass go call with player 
        # physically landing on/passing go
        if end_idx >= 40:
            self.pass_go()
        
        end_idx %= 40

        prop = self.board.properties[end_idx]
        action = prop.landing_action(player=self)

        # Advancing in the negative direction is direct
        if num_spaces < 0:
            self._waypoints = [
                Vector(
                    prop.get_landing_position(self)
                )
            ]

        # Advancing in positive direction respects corners
        else:
            self._waypoints = self._generate_waypoints(
                start_idx=start_idx,
                num_spaces=num_spaces,
            )

        # Update location and waypoints
        self._location_idx = end_idx
        self._move_to(
            destination=self._waypoints.pop(),
            next_action=action,
        )

        print(f"{self} moved {num_spaces} spaces to {prop}.")


    def advance_to(
        self, 
        prop: Property,
    ) -> None:
        
        num_spaces = prop.index - self._location_idx
        num_spaces %= 40
        self.advance(num_spaces)


    def pass_go(self):
        print(f"{self} passed GO! Collect $200.")
        self.deposit(200)


    def deposit(
        self, 
        amt,
    ) -> None:
        if amt < 0:
            raise ValueError(
                f"Invalid deposit amount: {amt}. "
                "Must be >= 0"
            )
        
        self._money += amt

        print(
            f"{self} collected ${amt} and "
            f"now has ${self.money}."
        )


    def withdraw(
        self, 
        amt: int
    ) -> None:
        if amt < 0:
            raise ValueError(
                f"Invalid withdrawal amount: {amt}. "
                "Must be >= 0"
            )

        if amt > self.money:
            raise InsufficientFundsError(
                f"{self} does not have enough money "
                "to cover ${amt} withdrawal."
            )
        
        self._money -= amt
        print(
            f"{self} withdrew ${amt} and "
            f"now has ${self.money}."
        )


    def update(
        self, 
        dt_ms: int
    ) -> None:

        match self.state:

            case PlayerState.READY:
                return

            case PlayerState.WAITING:
                if self.dice.state is DiceState.READY:
                    self._finish_action()

            case PlayerState.MOVING:
                self._elapsed_ms += dt_ms
                t = min(self._elapsed_ms / self._duration_ms, 1.0)
                
                self._pos = self._start_pos.lerp(
                    self._target_pos, t,
                )

                self.rect.midbottom = self._pos

                if t >= 1.0:
                    if self._waypoints:
                        self._start_segment(
                            self._waypoints.pop(),
                            self._move_speed,
                        )

                    else:
                        self._finish_action()

            case _:
                raise RuntimeError(
                    "Unexpected player state for "
                    f"{self}: {self._state}."
                )

            
    def _finish_action(self) -> None:
        action = self._next_action
        self.set_state(PlayerState.READY)
        if action is not None:
            action()

    
    def _move_to(
        self,
        destination: Point,
        speed: float = 500.0,
        *,
        next_action: PlayerAction | None = None,
    ) -> None:
        
        if self.state is not PlayerState.READY:
            raise NotReadyError(
                f"Movement initiated while {self} "
                f"is {self._state.value}."
            )

        if speed <= 0:
            raise ValueError(
                f"Invalid movement speed: {speed}. "
                "Speed must be a positive integer."
            )

        self._move_speed = speed
        
        self.set_state(
            state=PlayerState.MOVING, 
            next_action=next_action,
        )
        
        self._start_segment(
            destination=destination,
            speed=speed,
        )


    def _start_segment(
        self, 
        destination: Point, 
        speed: float
    ) -> None:
        self._start_pos = self._pos.copy()
        self._target_pos = Vector(destination)

        distance = self._start_pos.distance_to(
            self._target_pos
        )

        self._duration_ms = max(
            1.0,
            distance / speed * 1000    
        )

        self._elapsed_ms = 0


    def _snap_to(
        self, 
        destination: Point, 
        ) -> None:
        
        self._pos = Vector(destination)
        self.rect.midbottom = self._pos


    def _generate_waypoints(
        self, 
        start_idx: int, 
        num_spaces: int,
    ) -> list[Point]:

        end_idx = start_idx + num_spaces
        destination_idx = end_idx % 40

        first_corner =(start_idx // 10 + 1) * 10

        corner_indices = range(
            first_corner,
            end_idx,
            10,
        )

        waypoints = []
    
        for index in corner_indices:
            prop = self._board.properties[index % 40]
            waypoints.append(
                prop.rect.center + self._board.offset
            )

        destination = self._board.properties[
            destination_idx
        ]

        waypoints.append(
            destination.get_landing_position(self)
        )

        return waypoints[::-1]


    def _render_image(
        self, 
    ) -> pg.Surface:
        image = Surface(
            size=(PLAYER_SIZE, PLAYER_SIZE),
            flags=pg.SRCALPHA,
        )
        idx = len(self._board.players)
        color = (
            "#FF6B6B",
            "#FFA94D",
            "#FFE066",
            "#69DB7C",
            "#66D9E8",
            "#74A9FF",
            "#B197FC",
            "#F783D0",
        )[idx]
        
        image.fill(color=color)
        
        rect = image.get_frect()
        
        font = PLAYER_FONT
        
        text = font.render(
            text=str(idx), 
            antialias=True, 
            color=("#181818")
        )
        text_rect = text.get_frect(
            center = rect.center
        )
        
        image.blit(text, text_rect)
        
        return image


    def __str__(self) -> str:
        return self.name