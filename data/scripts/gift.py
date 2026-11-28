import pygame
from .entity import PhysicsEntity 

class Gift(PhysicsEntity):
    SPRITE_WIDTH = 16
    SPRITE_HEIGHT = 16

    def __init__(self, pos, exp):
        super().__init__(pos=pos, name='gift', action='idle', vel=(0, 0), acceleration=(0, 1), max_vel_y=5)
        self.ttl = exp

    def update(self):
        super().update()
        self.ttl -= 1