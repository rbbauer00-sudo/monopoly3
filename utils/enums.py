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
