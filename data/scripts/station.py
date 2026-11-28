import pygame
from .entity import Entity
from . import config

class Station(Entity):
    def __init__(self):
        # Initialize the station with a name and location
        print("Station initialized")
        width, height = config.GAME_SIZE
        super().__init__((width//2 -32, 0), 'station', 'idle')
        #super().__init__((0, 0), 'station', 'idle')

    