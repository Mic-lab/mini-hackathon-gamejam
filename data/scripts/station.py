import pygame
from .entity import Entity
from . import config
from . import sfx
from .gift import Gift
from .particle import ParticleGenerator

class Station(Entity):
    SPRITE_WIDTH = 64
    SPRITE_HEIGHT = 64

<<<<<<< HEAD
    def __init__(self, game, disabled = False):
        # Initialize the station with a name and location
=======
    def __init__(self, gift_manager, disabled = False):
>>>>>>> 6fe9c20 (randomly flip gift on x axis)
        print("Station initialized")
        self.clicked = False
        self.game = game
        self.gift_manager = game.gift_manager
        self.disabled = disabled
        super().__init__((config.GAME_SIZE_WIDTH//2 -self.SPRITE_WIDTH//2, 0), 'station', 'idle')

    def update(self, inputs, click_sound='click.wav'):
        super().update()
        if self.disabled:
            return
        if inputs['pressed'].get('mouse1'):
            self.clicked = True

        if self.clicked:
            sfx.sounds[click_sound].play()
            self.gift_manager.spawn_gift((self.rect.centerx - Gift.SPRITE_WIDTH//2, self.rect.bottom))
        self.update_cleanup()

    def update_cleanup(self):
        self.clicked = False
