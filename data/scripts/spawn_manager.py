from pygame import Vector2

from .timer import Timer

from .entity import Entity, PhysicsEntity
from .particle import ParticleGenerator
from . import config

class SpawnThing(Entity):

    def __init__(self, game, *args, **kwargs):
        self.game = game
        super().__init__(*args, **kwargs)

    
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

    def __init__(self, game) -> None:
        self.game = game
        self.spawned_objs = []
        self.t = 0
        self.rotation_speed = 3
        self.scroll = 0

    def update(self):

        new_objs = []
        for obj in self.spawned_objs:
            obj.real_pos[0] -= self.rotation_speed
            obj.update()

            if obj.pos[0] <= -64:
                obj.on_removal()
                continue
            new_objs.append(obj)


        if 1:
            spawned_obj = House(self.game,
                                pos=(config.screen_size[0], config.GROUND_LEVEL),
                                name='house', action='idle')
            spawned_obj.real_pos[1] -= 70
        # spawned_obj.real_pos[1] -= spawned_obj.rect.h

        # if self.t % 60 == 59:
        if self.t % 30 == 0:
            self.spawned_objs.append(spawned_obj)

        self.scroll += self.rotation_speed

        self.t += 1

    def render(self, surf, offset=(0, 0)):
        for obj in self.spawned_objs:
            obj.render(surf, offset=offset)
