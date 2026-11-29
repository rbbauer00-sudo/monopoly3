from utils import ColorGroup, PropertyType

__all__ = ["PROPERTY_DATA"]

HOUSE_PRICES = {

    ColorGroup.DARK_PURPLE: 50,
    ColorGroup.LIGHT_BLUE: 50,
    ColorGroup.PINK: 100,
    ColorGroup.ORANGE: 100,
    ColorGroup.RED: 150,
    ColorGroup.YELLOW: 150,
    ColorGroup.GREEN: 200,
    ColorGroup.DARK_BLUE: 200,

}


PROPERTY_DATA = [

    {
        "name": "Go", 
        "property_type": PropertyType.FREE_SPACE, 
        "color_group": None, 
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (10, 10),
    },
    
    {
        "name": "Mediterranean Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.DARK_PURPLE,
        "purchase_price": 60,
        "rent_values": [2, 10, 30, 90, 160, 250],
        "grid_pos": (9, 10),
    },

    {
        "name": "Community Chest",
        "property_type": PropertyType.CARD,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (8, 10),
    },

        {
        "name": "Baltic Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.DARK_PURPLE,
        "purchase_price": 60,
        "rent_values": [4, 20, 60, 180, 320, 450],
        "grid_pos": (7, 10),
    },

    {
        "name": "Income Tax",
        "property_type": PropertyType.TAX,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (6, 10),
    },

    {
        "name": "Reading Railroad",
        "property_type": PropertyType.RAILROAD,
        "color_group": ColorGroup.RAILROAD,
        "purchase_price": 200,
        "rent_values": None,
        "grid_pos": (5, 10),
    },

    {
        "name": "Oriental Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.LIGHT_BLUE,
        "purchase_price": 100,
        "rent_values": [6, 30, 90, 270, 400, 550],
        "grid_pos": (4, 10),
    },

    {
        "name": "Chance",
        "property_type": PropertyType.CARD,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (3, 10),
    },

    {
        "name": "Vermont Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.LIGHT_BLUE,
        "purchase_price": 50,
        "rent_values": [6, 30, 90, 270, 400, 550],
        "grid_pos": (2, 10),
    },

    {
        "name": "Connecticut Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.LIGHT_BLUE,
        "purchase_price": 120,
        "rent_values": [8, 40, 100, 300, 450, 600],
        "grid_pos": (1, 10),
    },

    {
        "name": "Just Visiting",
        "property_type": PropertyType.FREE_SPACE,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (0, 10),
    },

    {
        "name": "St. Charles Place",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.PINK,
        "purchase_price": 140,
        "rent_values": [10, 50, 150, 450, 625, 750],
        "grid_pos": (0, 9),
    },

    {
        "name": "Electric Company",
        "property_type": PropertyType.UTILITY,
        "color_group": ColorGroup.UTILITY,
        "purchase_price": 150,
        "rent_values": None,
        "grid_pos": (0, 8),
    },

    {
        "name": "States Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.PINK,
        "purchase_price": 140,
        "rent_values": [10, 50, 150, 450, 625, 750],
        "grid_pos": (0, 7),
    },

    {
        "name": "Virginia Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.PINK,
        "purchase_price": 160,
        "rent_values": [12, 60, 180, 500, 700, 900],
        "grid_pos": (0, 6),
    },

    {
        "name": "Pennsylvania Railroad",
        "property_type": PropertyType.RAILROAD,
        "color_group": ColorGroup.RAILROAD,
        "purchase_price": 200,
        "rent_values": None,
        "grid_pos": (0, 5),
    },

    {
        "name": "St. James Place",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.ORANGE,
        "purchase_price": 180,
        "rent_values": [14, 70, 200, 550, 750, 950],
        "grid_pos": (0, 4),
    },

    {
        "name": "Community Chest",
        "property_type": PropertyType.CARD,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (0, 3),
    },

    {
        "name": "Tennessee Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.ORANGE,
        "purchase_price": 180,
        "rent_values": [14, 70, 200, 550, 750, 950],
        "grid_pos": (0, 2),
    },

    {
        "name": "New York Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.ORANGE,
        "purchase_price": 200,
        "rent_values": [16, 80, 220, 600, 800, 1000],
        "grid_pos": (0, 1),
    },

    {
        "name": "Free Parking",
        "property_type": PropertyType.FREE_SPACE,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (0, 0),
    },

    {
        "name": "Kentucky Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.RED,
        "purchase_price": 220,
        "rent_values": [18, 90, 250, 700, 875, 1050],
        "grid_pos": (1, 0),
    },

    {
        "name": "Chance",
        "property_type": PropertyType.CARD,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (2, 0),
    },

    {
        "name": "Indiana Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.RED,
        "purchase_price": 220,
        "rent_values": [18, 90, 250, 700, 875, 1050],
        "grid_pos": (3, 0),
    },

    {
        "name": "Illinois Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.RED,
        "purchase_price": 240,
        "rent_values": [20, 100, 300, 750, 925, 1100],
        "grid_pos": (4, 0),
    },

    {
        "name": "B & O Railroad",
        "property_type": PropertyType.RAILROAD,
        "color_group": ColorGroup.RAILROAD,
        "purchase_price": 200,
        "rent_values": None,
        "grid_pos": (5, 0),
    },

    {
        "name": "Atlantic Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.YELLOW,
        "purchase_price": 260,
        "rent_values": [22, 110, 330, 800, 975, 1150],
        "grid_pos": (6, 0),
    },

    {
        "name": "Ventnor Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.YELLOW,
        "purchase_price": 260,
        "rent_values": [22, 110, 330, 800, 975, 1150],
        "grid_pos": (7, 0),

    },

    {
        "name": "Water Works",
        "property_type": PropertyType.UTILITY,
        "color_group": ColorGroup.UTILITY,
        "purchase_price": 150,
        "rent_values": None,
        "grid_pos": (8, 0),
    },

    {
        "name": "Marvin Gardens",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.YELLOW,
        "purchase_price": 280,
        "rent_values": [24, 120, 360, 850, 1025, 1200],
        "grid_pos": (9, 0),        
    },

    {
        "name": "Go to Jail!",
        "property_type": PropertyType.JAIL,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (10, 0),
    },

    {
        "name": "Pacific Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.GREEN,
        "purchase_price": 300,
        "rent_values": [26, 130, 390, 900, 1100, 1275],
        "grid_pos": (10, 1),
    },

    {
        "name": "North Carolina Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.GREEN,
        "purchase_price": 300,
        "rent_values": [26, 130, 390, 900, 1100, 1275],
        "grid_pos": (10, 2),
    },

    {
        "name": "Community Chest",
        "property_type": PropertyType.CARD,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (10, 3),
    },

    {
        "name": "Pennsylvania Avenue",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.GREEN,
        "purchase_price": 300,
        "rent_values": [28, 150, 450, 1000, 1200, 1400],
        "grid_pos": (10, 4),
    },

    {
        "name": "Short Line Railroad",
        "property_type": PropertyType.RAILROAD,
        "color_group": ColorGroup.RAILROAD,
        "purchase_price": 200,
        "rent_values": None,
        "grid_pos": (10, 5),
    },

    {
        "name": "Chance",
        "property_type": PropertyType.CARD,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (10, 6),
    },

    {
        "name": "Park Place",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.DARK_BLUE,
        "purchase_price": 350,
        "rent_values": [35, 175, 500, 1100, 1300, 1500],
        "grid_pos": (10, 7),
    },

    {
        "name": "Luxury Tax",
        "property_type": PropertyType.TAX,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (10, 8),
    },

    {
        "name": "Boardwalk",
        "property_type": PropertyType.STREET,
        "color_group": ColorGroup.DARK_BLUE,
        "purchase_price": 400,
        "rent_values": [50, 200, 600, 1400, 1700, 2000],
        "grid_pos": (10, 9),
    },

    {
        "name": "In Jail",
        "property_type": PropertyType.JAIL,
        "color_group": None,
        "purchase_price": None,
        "rent_values": None,
        "grid_pos": (0, 10),
    },

]
