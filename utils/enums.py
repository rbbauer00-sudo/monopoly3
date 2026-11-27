from enum import Enum


class DiceStatus(Enum):
    READY = "ready for input"
    ROLLING = "rolling"


class PropertyType(Enum):
    
    STREET = "Street"
    RAILROAD = "Railroad"
    UTILITY = "Utility"
    CARD = "Card"
    TAX = "Tax"
    JAIL = "Jail"
    FREE_SPACE = "Free Space"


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


class PlayerStatus(Enum):
    READY = "waiting for player input"
    WAITING_ON_DICE_FOR_TURN = "waiting on dice for turn"
    MOVING = "moving"
    RESOLVING_ACTION = "resolving landing action"
    ACTION_COMPLETE = "comleting landing action"
    IN_JEOPARDY = "at risk of bankruptcy"