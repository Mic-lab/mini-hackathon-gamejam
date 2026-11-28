import pygame
from .entity import PhysicsEntity
from . import config
from . import sfx
from .gift import Gift
from .particle import ParticleGenerator

class Station(PhysicsEntity):
    SPRITE_WIDTH = 64
    SPRITE_HEIGHT = 64
    BASE_E_SPEED = 3

    def __init__(self, game, disabled = False):
        self.clicked = False
        self.game = game
        self.disabled = disabled
        self.e_speed = self.BASE_E_SPEED
        super().__init__(pos=(config.GAME_SIZE_WIDTH//2 -self.SPRITE_WIDTH//2, 0), name='station', action='idle')

    def update(self, inputs, collisions, click_sound='click.wav'):
        super().update(collisions)
        if self.disabled:
            return

        if inputs['pressed'].get('mouse1') or inputs['pressed'].get('space'):
            self.clicked = True

        self.vel = [0, 0]
        if inputs['held'].get('a'):
            self.vel[0] -= self.e_speed
            self.animation.flip[0] = True
        elif inputs['held'].get('d'):
            self.vel[0] += self.e_speed
            self.animation.flip[0] = False

        if self.clicked:
            sfx.sounds['gift_drop.wav'].play()
            self.game.gift_manager.spawn_gift((self.rect.centerx - Gift.SPRITE_WIDTH//2, self.rect.bottom))
        self.update_cleanup()

        if self.real_pos.x + self.SPRITE_WIDTH > config.GAME_SIZE_WIDTH + self.SPRITE_WIDTH:
            self.real_pos = pygame.Vector2(-self.SPRITE_WIDTH + 2, self.pos.y)
        if self.real_pos.x < -self.SPRITE_WIDTH:
          self.real_pos = pygame.Vector2(config.GAME_SIZE_WIDTH - 2, self.real_pos.y)

    def update_cleanup(self):
        self.clicked = False
