from enum import Enum, auto


class ColorGroup(Enum):

    DARK_PURPLE = "Dark Purple"
    LIGHT_BLUE = "Light Blue"
    PINK = "Pink"
    ORANGE = "Orange"
    RED = "Red"
    YELLOW = "Yellow"
    GREEN = "Green"
    DARK_BLUE = "Dark Blue"
    RAILROAD = "Railroad"
    UTILITY = "Utility"


class DiceState(Enum):
    READY = "ready for input"
    ROLLING = "rolling"
    #REBOUNDING
    #LAUNCHED
    #SLOWING
    #STOPPED
    #HOLDING


class PlayerState(Enum):
    READY = "available for player input"
    IDLE = "available for new action, but not player input"
    ROLLING = "waiting on dice to roll"
    MOVING = "moving around the board"
    WAITING = "waiting for player decision"

    
class PropertyType(Enum):
    
    STREET = "Street"
    RAILROAD = "Railroad"
    UTILITY = "Utility"
    CARD = "Card"
    TAX = "Tax"
    JAIL = "Jail"
    FREE_SPACE = "Free Space"


class MessageType(Enum):
    GENERAL = auto()
    TURN = auto()
    MOVEMENT = auto()
    TRANSACTION = auto()
    PROPERTY = auto()
    CARD = auto()
    JAIL = auto()
    BANKRUPTCY = auto()