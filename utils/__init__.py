from __future__ import annotations
import pygame as pg
import logging

from pygame import Event, Rect, FRect
from pygame.math import Vector2 as Vector
from pygame.typing import Point, ColorLike, RectLike
from random import randint, uniform, choice, shuffle
from typing import TYPE_CHECKING, Any
from collections.abc import Callable
from abc import ABC, abstractmethod

from pygame.surface import Surface
from pygame.sprite import Sprite, AbstractGroup, Group as SpriteGroup
from pygame.font import Font, SysFont
from pygame.time import Clock

from .constants import *
from .enums import *
from .helpers import *
from .property_data import *
from .fonts import *

DiceResult = tuple[int, int]
rent_list = tuple[int, int, int, int, int, int]

class GameRuleViolation(Exception):...