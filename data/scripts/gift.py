import pygame
import random
from. import config
from .entity import PhysicsEntity 
from .particle import ParticleGenerator
from .font import fonts
from .timer import Timer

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
            if self.real_pos.y > config.GAME_SIZE_HEIGHT - 16:
                self.missed = True
                self.game.timebar.tick(self.game.timebar.MISSTARGT_AMOUNTMS)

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

        if collided_entity.complete == False:
            self.game.timebar.tick(self.game.timebar.HITTARGT_AMOUNTMS)
        else:
            self.game.timebar.tick(self.game.timebar.MISSTARGT_AMOUNTMS)

        self.game.timebar.tick(self.game.timebar.HITTARGT_AMOUNTMS)

        v = self.game.timebar.HITTARGT_AMOUNTMS
        text_surf = fonts['regular'].get_surf(f'+ {v}')
        self.game.flashing_texts.append((text_surf, Timer(60), list(self.rect.center)))

        
        def p1():
            base_particle = ParticleGenerator.TEMPLATES['sparks']['base_particle']()
            base_particle.color = (255, 100, 120)
            return base_particle

        def p2():
            base_particle = ParticleGenerator.TEMPLATES['sparks']['base_particle']()
            base_particle.color = (100, 255, 120)
            return base_particle

        def p3():
            base_particle = ParticleGenerator.TEMPLATES['sparks']['base_particle']()
            base_particle.color = (240, 240, 255)
            return base_particle

        for i in range(1):
            for p in (p1, p2, p3):
                particle_gen = ParticleGenerator.from_template(
                        collided_entity.rect.center,
                        'sparks',
                        base_particle=p
                        )
                self.game.particle_gens.append(particle_gen)

        collided_entity.on_gift_contact(self)
        
        self.game.shake_screen(2.5)

        self.collided_entity = collided_entity
        return super().on_collide(collided_entity)
