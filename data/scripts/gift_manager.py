import pygame
from .gift import Gift

GIFT_EXP_FRAMES = 300

class GiftManager:
    def __init__(self):
        self.gifts = []
        self.expframes = GIFT_EXP_FRAMES

    def spawn_gift(self, pos):
        gift = Gift(pos, self.expframes)
        self.gifts.append(gift)

    def update(self):
        self.clear_expired_gifts()
        for gift in self.gifts:
            gift.update()

    def render(self, surf):
        for gift in self.gifts:
            gift.render(surf)

    def clear_gifts(self):
        self.gifts = []

    def clear_expired_gifts(self):
        self.gifts = [gift for gift in self.gifts if gift.ttl > 0]