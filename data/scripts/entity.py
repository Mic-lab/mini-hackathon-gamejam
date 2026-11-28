import pygame
from math import atan, pi
from pygame import Vector2
from .animation import Animation
    
class Entity:
    def __init__(self, pos, name, action=None, flip=None):
        self.real_pos = Vector2(pos)
        self.name = name
        self.animation = Animation(name, action, flip)

    @property
    def pos(self):
        return Vector2(int(self.real_pos[0]), int(self.real_pos[1]))

    def change_pos(self, change_vec):
        # Did not want to use a setter method because it wouldn't be
        # called if you only touch one axis (like pos.x += x)
        
        # self._real_pos = self.pos + change_vec 
        if change_vec.x:
            self.real_pos.x = self.pos.x + change_vec.x
        if change_vec.y:
            self.real_pos.y = self.pos.y + change_vec.y

    @property
    def rect(self) -> pygame.Rect:
        return pygame.Rect(*(self.animation.rect.topleft + self.pos), *self.animation.rect.size)

    @property
    def img(self) -> pygame.Surface:
        return self.animation.img

    def update(self):
        return self.animation.update()

    def render(self, surf, offset=(0, 0)):

        # try:
        #     # pygame.draw.rect(surf, (255, 0, 0), self.rect, width=1)
        #     pygame.draw.rect(surf, (255, 0, 0), (*(self.pos+offset), *self.img.get_size()), width=1)
        # except KeyError: pass

        surf.blit(self.img, self.pos + offset)

    def __repr__(self):
        return f'<{self.name}>'

class PhysicsEntity(Entity):

    def __init__(self, vel=(0, 0), acceleration=(0, 0), max_vel=9999, max_vel_y=9999, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.vel = Vector2(vel)
        self.acceleration = Vector2(acceleration)
        self.max_vel = max_vel
        self.max_vel_y = max_vel_y
        self.collision_directions = {'up': False,
                                     'right': False,
                                     'down': False,
                                     'left': False}

    def on_collide(self, collided_entity):
        pass

    @property
    def angle(self):
        angle = self.vel.angle_to(Vector2(1, 0))
        return angle

    def update(self, rects=None):
        output = super().update()

        self.move(rects)
        self.vel += self.acceleration
        self.vel.y = min(self.vel.y, self.max_vel_y)
        if self.vel.length() > self.max_vel:
            self.vel.scale_to_length(self.max_vel)

        return output

    def move(self, entities):
        if not entities:
            self.real_pos += self.vel
            return

        self.collision_directions = {'up': False,
                                     'right': False,
                                     'down': False,
                                     'left': False}

        for axis in range(2):
            self.resolve_collisions(axis, entities)

    def resolve_collisions(self, axis, entities):
        # NOTE: Instead of breaking when finding tiles, it can also be useful
        # to append all collided tiles to the collisions directions
        self.real_pos[axis] += self.vel[axis]
        direction = None
        for e in entities:
            rect = e.rect
            if self.rect.colliderect(rect):
                if axis == 0:
                    if self.vel[0] > 0:
                        delta = self.rect.right - rect.left
                        direction = 'right'
                    elif self.vel[0] < 0:
                        delta = self.rect.left - rect.right
                        direction = 'left'
                    else:
                        delta = 0
                        print(f'[WARNING] {self} Didn\'t resolve collision last frame or rect changed sizes ({axis=})')
                elif axis == 1:
                    if self.vel[1] < 0:
                        delta = self.rect.top - rect.bottom
                        direction = 'top'
                    elif self.vel[1] > 0:
                        delta = self.rect.bottom - rect.top
                        direction = 'down'
                    else:
                        delta = 0
                        print(f'[WARNING] {self} Didn\'t resolve collision last frame or rect changed sizes ({axis=})')

                v = Vector2(0, 0)
                v[axis] = delta
                if self.name != 'boss':
                    self.change_pos(-v)

                if direction: self.collision_directions[direction] = True
                self.on_collide(e)
                return


