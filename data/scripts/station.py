import pygame
from .entity import Entity
from . import config
from . import sfx
from .gift import Gift

class Station(Entity):
    SPRITE_WIDTH = 64
    SPRITE_HEIGHT = 64

    def __init__(self, gift_manager, disabled = False):
        # Initialize the station with a name and location
        print("Station initialized")
        self.clicked = False
        self.gift_manager = gift_manager
        self.disabled = disabled
        super().__init__((config.GAME_SIZE_WIDTH//2 -self.SPRITE_WIDTH//2, 0), 'station', 'idle')

    def update(self, inputs, click_sound='click.wav'):
        if self.disabled:
            return
        if inputs['pressed'].get('mouse1'):
            self.clicked = True

        if self.clicked:
            sfx.sounds[click_sound].play()
            self.gift_manager.spawn_gift((self.rect.centerx - Gift.SPRITE_WIDTH//2, self.rect.centery))
        self.update_cleanup()

    def update_cleanup(self):
        self.clicked = False
        # print("Station cleaned up")
