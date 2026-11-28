import pygame
from .gift import Gift

GIFT_EXP_FRAMES = 300

class GiftManager:
    def __init__(self, game):
        self.game = game
        self.gifts = []
        self.expframes = GIFT_EXP_FRAMES

    def spawn_gift(self, pos):
        gift = Gift(self.game, pos, self.expframes)
        self.gifts.append(gift)

    def update(self):

        # ground_obj_rects = []
        # for ground_obj in self.game.spawn_manager.spawned_objs:
        #     ground_obj_rects.append(ground_obj.rect)

        for gift in self.gifts:
            collisions = self.game.spawn_manager.spawned_objs.copy()
            if self.game.boss:
                collisions.append(self.game.boss)
            gift.update(collisions)
        self.clear_expired_gifts()

    def render(self, surf, offset=(0, 0)):
        for gift in self.gifts:
            gift.render(surf, offset)

    def clear_gifts(self):
        self.gifts = []

    def clear_expired_gifts(self):
        self.gifts = [gift for gift in self.gifts if gift.is_alive]
