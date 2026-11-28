from .entity import Entity, PhysicsEntity
from . import config

class SpawnThing(Entity):
    
    def on_removal(self):
        pass


class SpawnManager:

    def __init__(self) -> None:
        self.spawned_objs = []
        self.t = 0
        self.rotation_speed = 3

    def update(self):

        new_objs = []
        for obj in self.spawned_objs:
            obj.real_pos[0] -= self.rotation_speed
            obj.update()

            if obj.pos[0] <= -64:
                obj.on_removal()
                continue
            new_objs.append(obj)


        spawned_obj = SpawnThing(pos=(config.screen_size[0], config.GROUND_LEVEL), name='side', action='idle')
        # spawned_obj = Entity(pos=(config.screen_size[0], 0), name='side', action='idle')
        # spawned_obj.real_pos[1] -= spawned_obj.rect.h

        if self.t % 60 == 59:
            self.spawned_objs.append(spawned_obj)

        self.t += 1

    def render(self, surf, offset=(0, 0)):
        for obj in self.spawned_objs:
            obj.render(surf, offset=offset)
