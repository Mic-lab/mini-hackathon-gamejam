import pygame
from pygame import Vector2
from . import colors
from .font import fonts
from .timer import Timer
from . import sfx
from .entity import Entity, PhysicsEntity
from .particle import ParticleGenerator
from . import config
import random

class SpawnThing(Entity):

    def __init__(self, game, *args, **kwargs):
        self.game = game
        super().__init__(*args, **kwargs)
        self.complete = False

    def on_gift_contact(self, gift):
        sfx.sounds['success.wav'].play()
        self.animation.set_action('complete')
        self.game.spawn_manager.circles.append((self, Timer(20)))



        if self.complete:
            v = int(self.game.timebar.HITTARGT_AMOUNTMS_REDUCED)
        else:
            v = self.game.timebar.HITTARGT_AMOUNTMS
            self.complete = True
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








    
    def on_removal(self):
        pass

class House(SpawnThing):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.t = 0

    def update(self):


        if self.t % 4 == 0:
            def particle_creator():
                base_particle = ParticleGenerator.TEMPLATES['smoke']['base_particle']()
                base_particle.vel[0] = -self.game.spawn_manager.rotation_speed
                return base_particle
            particle_gen = ParticleGenerator.from_template(
                    self.rect.center,
                    'smoke',
                    base_particle=particle_creator)

            self.particle_generator = particle_gen

            self.particle_generator.pos = self.rect.midtop + Vector2(5, 2)
            self.particle_generator.timer = Timer(1)
            self.game.particle_gens.append(self.particle_generator)
        self.t += 1
        return super().update()

    def render(self, surf, offset=(0, 0)):
        return super().render(surf, offset)

    def on_removal(self):
        pass


class SpawnManager:

    def __init__(self, game, initialSpawnDelay = 0) -> None:
        self.game = game
        self.spawned_objs = []
        self.t = 0
        self.rotation_speed = 2
        self.scroll = 0
        self.next_t = 1
        self.circles = []
        self.disabled = False

    def update(self):
        new_objs = []
        for obj in self.spawned_objs:
            obj.real_pos[0] -= self.rotation_speed
            obj.update()

            if obj.pos[0] <= -64:
                obj.on_removal()
                continue
            new_objs.append(obj)


        if self.t % self.next_t == 0 and self.disabled == False:

            if 1:
                name = random.choice(('house', 'house1', 'house2'))
                spawned_obj = House(self.game,
                                    pos=(config.GAME_SIZE_WIDTH, config.GROUND_LEVEL),
                                    name=name, action='idle')
                spawned_obj.real_pos[1] -= 70


            self.spawned_objs.append(spawned_obj)
            self.next_t = random.randint(30, 80)
            self.t = 0




        self.scroll += self.rotation_speed

        self.t += 1

        for house, timer in self.circles:
            timer.update()

    def render(self, surf, offset=(0, 0)):
        for obj in self.spawned_objs:
            obj.render(surf, offset=offset)

        new_circles = []
        for house, timer in self.circles:
            w = int(20 * (1-timer.ratio)) + 1
            r = int(40*(timer.ratio)) + 1
            pygame.draw.circle(surf, colors.RED_1, house.rect.center, r, w)
            if timer.done:
                continue
            new_circles.append((house, timer))
        self.circles = new_circles
