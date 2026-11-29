import pygame
import random
from. import config
from .entity import PhysicsEntity 
from .particle import ParticleGenerator
from .font import fonts
from .timer import Timer
from . import sfx
from .spawn_manager import House

class Gift(PhysicsEntity):
    SPRITE_WIDTH = 16
    SPRITE_HEIGHT = 16

    def __init__(self, game, pos, exp):
        self.game = game
        name = random.choice(('gift', 'gift2'))
        flip = random.choice(([True, False], [False, False]))
        super().__init__(pos=pos, name=name, action='idle', vel=(0, 0), acceleration=(0, 1), max_vel_y=3, flip=flip)
        self.ttl = exp
        self.collided_entity = None
        self.t = 0
        self.missed = False

    def update(self, rects):
        super().update(rects)
        self.ttl -= 1
        self.t += 1

        if self.missed == False:
            self.on_missed()

    @property
    def is_alive(self):
        if self.ttl < 0: return False
        if self.collided_entity:
            return False
        return True

    @property
    def img(self):
        og_img = super().img
        return pygame.transform.rotate(og_img, self.t*10)

    def on_collide(self, collided_entity):

        # if collided_entity.complete == False:
        #     self.game.timebar.tick(self.game.timebar.HITTARGT_AMOUNTMS)
        # else:
        #     self.game.timebar.tick(self.game.timebar.MISSTARGT_AMOUNTMS)

        self.game.timebar.tick(self.game.timebar.HITTARGT_AMOUNTMS)
        collided_entity.on_gift_contact(self)

        print(type(collided_entity) == House)
        
        self.collided_entity = collided_entity
        return super().on_collide(collided_entity)

    def on_missed(self):
        if (self.game.disable_missed == True):
            return
        if self.real_pos.y > config.GAME_SIZE_HEIGHT - 16:
            self.missed = True
            self.game.timebar.tick(self.game.timebar.MISSTARGT_AMOUNTMS)
            sfx.sounds['error.wav'].play()
        
