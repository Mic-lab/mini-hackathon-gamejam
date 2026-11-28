import pygame

from .timer import Timer
from .entity import PhysicsEntity
from . import sfx
from .font import fonts
from .particle import ParticleGenerator

class Boss(PhysicsEntity):

    def __init__(self, game, pos):
        self.game = game
        name = 'boss'
        super().__init__(pos=pos, name=name, action='idle')
        self.max_vel = 5
        self.invincible_timer = Timer(60)
        self.hp = 200
        self.complete = True

    def on_removal(self):
        pass

    def update(self, entities=None):
        super().update(entities)
        station = self.game.station
        dist = pygame.Vector2(self.rect.center) - station.rect.center
        dist *= -1

        if dist:
            dist.scale_to_length(0.1)
        else:
            dist = pygame.Vector2(0.1, 0)

        dist: pygame.Vector2
        self.vel += dist
        self.invincible_timer.update()

    def on_collide(self, collided_entity):
        if collided_entity is self.game.station:
            if not self.invincible_timer.done: return
            self.invincible_timer.reset()
            self.game.timebar.tick(self.game.timebar.MISSTARGT_AMOUNTMS)

        return super().on_collide(collided_entity)

    def on_gift_contact(self, gift):
        self.hp -= 1


        sfx.sounds['success.wav'].play()
        # self.animation.set_action('complete')
        self.game.spawn_manager.circles.append((self, Timer(20)))




        v = 50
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
                        self.rect.center,
                        'sparks',
                        base_particle=p
                        )
                self.game.particle_gens.append(particle_gen)

        self.game.shake_screen(2)

    def render(self, surf, offset=(0, 0)):
        super().render(surf, offset=offset)
