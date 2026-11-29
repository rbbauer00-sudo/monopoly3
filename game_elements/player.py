from utils import *
logger = logging.getLogger(__name__)
if TYPE_CHECKING:
        from .board import Board
        from .property import Property
        class Card:...


class Player(Sprite):
    
    #=============================
    # SETUP
    #=============================
    
    def __init__(
            self, 
            board: Board,
            player_grp: SpriteGroup,
        ) -> None:
            
            super().__init__(player_grp)
            self._board = board
            self.messages = board.messages
            self.dice = board.game.dice
    
            # Player Data
            self._name: str = ""
            self._index: int = 0
            self._money: int = 0
            self.total_debt: int = 0
            self._is_bankrupt: bool = False
            self.goojf_cards: list[Card] = []
            self.rolled_doubles_count: int = 0
            self.jail_release_attempts: int = 0
    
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
            self._pending_action: PlayerAction | None = None
    
            # pg.Sprite Requirements
            self.image = Surface((1,1), pg.SRCALPHA)
            self.rect = FRect(0,0,1,1)


    @property
    def index(self) -> int:
        return self._index


    @property
    def board(self) -> Board:
        return self._board


    @property
    def name(self) -> str:
        return self._name



    #=============================
    # STATE MANAGMENT
    #=============================

    @property
    def state(self) -> PlayerState:
        return self._state


    def _set_state(
        self,
        *,
        expected: PlayerState,
        new_state: PlayerState,
    ) -> None:
        if self._state != expected:
            raise RuntimeError(
            f"Cannot enter {new_state.name} "
            f"from {self._state.name}. "
            f"Expected {expected.name}."
            )

        self._state = new_state
        
        logger.debug(
            "Player.state changed from %s to %s.", 
            expected, 
            new_state
        )


    def _expect_states(self, *expected: PlayerState) -> None:
        if self.state not in expected:
            caller = sys._getframe(1).f_code.co_name
            expected_names = " | ".join(s.name for s in expected)

            raise RuntimeError(
                f"{type(self).__name__}.{caller}(): "
                f"Expected {expected_names}, "
                f"found {self.state.name}."
            )


    def update(
        self, 
        dt_ms: int
    ) -> None:

        match self.state:

            case PlayerState.READY:
                return

            case PlayerState.ROLLING:
                if self.dice.state is DiceState.READY:
                    logger.debug("Player.update() transition: ROLLING -> IDLE")
                    self._set_state(
                         expected=PlayerState.ROLLING,
                         new_state=PlayerState.IDLE,
                    )
                    self._execute_pending_action()

            case PlayerState.MOVING:
                # Interpolate distance to target
                self._elapsed_ms += dt_ms
                t = min(
                    self._elapsed_ms / self._duration_ms
                    , 1.0,
                )
                
                self._pos = self._start_pos.lerp(
                    self._target_pos, t,
                )

                self.rect.midbottom = self._pos

                if t >= 1.0:
                    logger.debug("Player.update() transition: MOVING ->")
                    # Waypoint reached, assign new target
                    # Retain MOVING state
                    if self._waypoints:
                        logger.debug(
                            "Player.update() transition: MOVING -> "
                            "waypoint reached, assigning new target."
                        )
                        
                        self._start_segment(
                            self._waypoints.pop(),
                            self._move_speed,
                        )

                    # Final destination reached
                    # Release MOVING state
                    else:
                        logger.debug(
                            "Player.update() transition: MOVING -> "
                            "final destination reached.")
             
                        self._set_state(
                            expected=PlayerState.MOVING,
                            new_state=PlayerState.IDLE,
                        )
                        self._execute_pending_action()

            case PlayerState.IDLE | _:
                raise RuntimeError(
                    "Unexpected player state for "
                    f"{self}: {self._state}."
                )



    #=============================
    # PLAYER MOVEMENT & LOCATION
    #=============================

    @property
    def is_in_jail(self) -> bool:
        return self.location_idx == 40


    @property
    def landing_slot(self) -> int | None:
        return self._landing_slot


    @property
    def location_idx(self) -> int:
        return self._location_idx


    @property
    def location(self) -> Property:
        return self._board.properties[
            self._location_idx
        ]


    def advance(
        self, 
        num_spaces: int,
    ) -> None:
        logger.debug("advance(%s) called...", num_spaces)
        """Expects PlayerState.IDLE"""
        self._expect_states(PlayerState.IDLE)

        if self.is_in_jail:
            raise RuntimeError(
                "Player.advance() called while player"
                f"{self.index} is in jail."
            )

        if num_spaces == 0:
            raise ValueError(
                f"num_spaces cannot be zero."
            )
        
        start_idx = self.location_idx 
        end_idx = start_idx + num_spaces

        #TODO: Sync pass go call with player 
        # physically landing on/passing go
        if end_idx >= 40:
            self._pass_go()
        
        end_idx %= 40

        prop = self.board.properties[end_idx]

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

        # Assign landing action
        action = prop.landing_action(player=self)
        self._set_pending_action(action)
        
        # Move player
        self._location_idx = end_idx
        destination = self._waypoints.pop()
        self._move_to(destination)

        self.messages.post(
            f"{self} moved {num_spaces} spaces to {prop}.",
            category=MessageType.MOVEMENT,
        )
        
        logger.debug("advance(%s) ended.", num_spaces)


    def advance_to(
        self, 
        prop: Property,
    ) -> None:
        """Expects PlayerState.IDLE"""
        num_spaces = prop.index - self._location_idx
        num_spaces %= 40
        self.advance(num_spaces)


    def go_to_jail(self) -> None:
        """Expects PlayerState.IDLE"""
        self._expect_states(PlayerState.IDLE)
        
        if self.is_in_jail:
            raise RuntimeError(
                "Player.go_to_jail() called while "
                f"{self} is in jail."
            )

        self._location_idx = 40

        jail = self.board.properties[40]        

        action = jail.landing_action(self)
        self._set_pending_action(action)        
        
        destination = (
            jail.get_landing_position(self)
        )
        self._move_to(destination)

        self.messages.post(
            f"{self} was sent to jail!",
            category=MessageType.JAIL,
        )

    
    def _move_to(
        self,
        destination: Point,
        speed: float = 500.0,
    ) -> None:
        logger.debug("_move_to(%s) called...",destination)
        """Expects PlayerState.IDLE"""
        if speed <= 0:
            raise ValueError(
                f"Invalid movement speed: {speed}. "
                "Speed must be a positive integer."
            )

        self._move_speed = speed
        
        self._set_state(
            expected=PlayerState.IDLE,
            new_state=PlayerState.MOVING,
        )
        
        self._start_segment(
            destination=destination,
            speed=speed,
        )
        logger.debug("_move_to(%s) ended.", destination)


    def _start_segment(
        self, 
        destination: Point, 
        speed: float
    ) -> None:
        logger.debug("start_segment(%s) called...", destination)
        self._expect_states(PlayerState.MOVING)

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
        logger.debug("_start_segment(%s) ended.", destination)


            
    #=============================
    # PLAYER ACTIONS
    #=============================

    def _pass_go(self):

        self.messages.post(
            f"{self} passed GO! Collect $200.",
            category=MessageType.TRANSACTION,
        )

        self.deposit(200)


    def roll_for_turn(
        self, 
        force_val: int | None = None, 
        force_doubles: bool = False,
    ) -> None:
        logger.debug(
            "_roll_for_turn(force_val=%s, "
            "force_doubles=%s) called...", 
            force_val, 
            force_doubles,
        )

        """Expects PlayerState.READY"""
        self._set_state(
            expected=PlayerState.READY,
            new_state=PlayerState.ROLLING,
        )
        
        d1, d2 = self.dice.roll(
            force_val=force_val, 
            force_doubles=force_doubles,
        )

        roll_function = (
            self._roll_for_jail_release 
            if self.is_in_jail 
            else self._roll_to_advance
        )

        roll_function(d1, d2)
        
        logger.debug(
            "_roll_for_turn(force_val=%s, "
            "force_doubles=%s) ended.",
            force_val,
            force_doubles,
        )


    def _roll_to_advance(
            self, 
            d1: int,
            d2: int,
        ) -> None:
        logger.debug("_roll_to_advance(%s, %s) called...", d1, d2)

        self._expect_states(PlayerState.ROLLING)
        
        if self.is_in_jail:
            raise RuntimeError(
                "Player._roll_for_turn() called "
                f"while {self} is in jail."
            )

        num_spaces = d1 + d2

        self.messages.post(
            f"{self} rolled {num_spaces}.",
            category=MessageType.TURN,
        )

        if d1 == d2:
            self.rolled_doubles_count += 1

            self.messages.post(
                "DOUBLES!!! "
                f"({self.rolled_doubles_count})",
                category=MessageType.TURN
            )
        
        else:
            self.rolled_doubles_count = 0

        if self.rolled_doubles_count >= 3:
            self.go_to_jail()
            return

        def advance_action() -> None:
            self.advance(num_spaces)

        self._set_pending_action(advance_action)
        logger.debug("_roll_to_advance(%s, %s) ended...", d1, d2)


    def _roll_for_jail_release(
        self, 
        d1: int, 
        d2:int,
    ) -> None:

        self._expect_states(PlayerState.ROLLING)

        if not self.is_in_jail:
            raise RuntimeError(
                "Player._roll_for_jail_release() called "
                f"while {self} is not in jail."
            )

        released = False

        self.messages.post(
            f"{self} rolled to get out of jail.",
            category=MessageType.TURN,
        )

        num_spaces = d1 + d2
        doubles = d1 == d2
        
        if doubles:

            self.messages.post(
                "DOUBLES!!!",
                category=MessageType.TURN,
            )

            released = True

        else:        
            self.jail_release_attempts += 1

        if not released and self.jail_release_attempts >= 3:
            #TODO: option to use GOOJF card.
            #TODO: self.pay_debt(50)
            released = True
            pass

            self.messages.post(
                f"{self} remains in jail.",
                category=MessageType.TURN,
            )

            def jail_release_action() -> None:
                self.board.cycle_current_player()


        else:
            def jail_release_action() -> None:
                self._release_from_jail()
                self.advance(num_spaces)

        
        self._set_pending_action(
            jail_release_action
        )
        
        
        


    def _release_from_jail(self) -> None:
        """Expects PlayerState.IDLE"""
        self._expect_states(PlayerState.IDLE)
        if not self.is_in_jail:
            raise RuntimeError(
                "Player.release_from_jail() called "
                f"while {self} is not in jail."
            )
        self._location_idx = 10
        self.jail_release_attempts = 0
        
        self.messages.post(
            f"{self} was released from jail.",
            category=MessageType.TURN,
        )


    def _set_pending_action(
        self,
        action: PlayerAction,
    ) -> None:
        if self._pending_action is not None:
            raise RuntimeError(
                "A pending action already exists: "
                f"{self._pending_action}"
            )
        self._pending_action = action


    def _execute_pending_action(self) -> None:
        name = None if self._pending_action is None else self._pending_action.__name__
        logger.debug("_execute_pending_action(%s) called...", name)

        self._expect_states(PlayerState.IDLE)
        
        action = self._pending_action

        if action is None:
            raise RuntimeError(
                "No existing pending action to execute."
            )

        self._pending_action = None
        action()

        match self.state:
            case PlayerState.IDLE:
                if self._pending_action is not None:
                    raise RuntimeError(
                        "Unprocessed pending action."
                    )

                self._set_state(
                    expected=PlayerState.IDLE,
                    new_state=PlayerState.READY,
                )

            case PlayerState.MOVING:
                if self._pending_action is None:
                    raise RuntimeError(
                        "Movement initiated without a landing action."
                    )
                
        logger.debug("_execute_pending_action(%s) ended.", name)



    
    #=============================
    # PLAYER FINANCES
    #=============================

    @property
    def money(self) -> int:
        return self._money


    @property
    def is_bankrupt(self) -> bool:
        return self._is_bankrupt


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

        self.messages.post(
            f"{self} collected ${amt} and "
            f"now has ${self.money}.",
            category=MessageType.TRANSACTION,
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

        self.messages.post(
            f"{self} withdrew ${amt} and "
            f"now has ${self.money}.",
            MessageType.TRANSACTION,
        )


    def pay_debt(
        self, 
        debt: int, 
        *creditors: Player
    ) -> None:
        num_creditors = len(creditors)

        if self.total_debt != 0:
            raise RuntimeError(
                "Player already has outstanding debt "
                f"of ${self.total_debt}."
            )

        if debt <=0:
            raise ValueError(
                "Debt cannot be negative"
            )

        if any(creditor is self for creditor in creditors):
            raise ValueError(
                "Player cannot owe himself."
            )

        if len(set(creditors)) != num_creditors:
            raise ValueError(
                "Duplicate creditors are not allowed."
            )

        if debt == 0: 
            return
        
        names = (
            "the Bank" if not creditors
            else comma_formatted_str_list(
                *(creditor.name 
                for creditor in creditors)
            ))
        
        self.total_debt = debt * max(1, num_creditors)
        
        each = " each" if num_creditors > 1 else ""
        
        self.messages.post(
            f"{self} owes ${debt}{each} to {names}.",
            category=MessageType.TRANSACTION,
        )
        
        if self.total_debt <= self.money:
            self.withdraw(self.total_debt)

            for creditor in creditors:
                creditor.deposit(debt)
            
            self.total_debt = 0

            self.messages.post(
                f"{self} paid ${debt}{each} to {names}.",
                category=MessageType.TRANSACTION,
            )

        #TODO: Open debt resolution popup
    


    #=============================
    # UTILITY
    #=============================
    
    def reset(
        self, 
        name:str,
        index, 
        color,
    ) -> None:
        self._waypoints.clear()
        self._state = PlayerState.READY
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


    def set_landing_slot(self, slot: int | None) -> None:
        self._landing_slot = slot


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
            "#FF6B6B", "#FFA94D", "#FFE066", 
            "#69DB7C", "#66D9E8", "#74A9FF",
            "#B197FC", "#F783D0",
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