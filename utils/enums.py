from enum import Enum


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


class DiceStatus(Enum):
    READY = "ready for input"
    ROLLING = "rolling"
    #REBOUNDING
    #LAUNCHED
    #SLOWING
    #STOPPED
    #HOLDING


class PlayerState(Enum):
    READY = "waiting for player input"
    WAITING_ON_DICE = "waiting on dice"
    MOVING = "moving"
    RESOLVING_ACTION = "resolving landing action"

    
class PropertyType(Enum):
    
    STREET = "Street"
    RAILROAD = "Railroad"
    UTILITY = "Utility"
    CARD = "Card"
    TAX = "Tax"
    JAIL = "Jail"
    FREE_SPACE = "Free Space"

