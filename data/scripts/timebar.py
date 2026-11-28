import pygame
from . import config
from . import colors

class TimeBar():

    MAX_TIMEMS = 20000
    OUTTER_WIDTH = 80
    OUTTER_HEIGHT = 16
    MARGIN = 2
    HITTARGT_AMOUNTMS = 1000
    MISSTARGT_AMOUNTMS = 100
    COYOTE_TMEMS = 500

    def __init__(self, game):
        self.time = TimeBar.MAX_TIMEMS
        self.game = game
        self.pos = pygame.Vector2(8, 8)

    def tick(self, dtms):
        if (self.time > -self.COYOTE_TMEMS):
            self.time = min(self.time + dtms, TimeBar.MAX_TIMEMS)
        if (self.time < -self.COYOTE_TMEMS):
            self.time = -self.COYOTE_TMEMS

    def update(self):
        self.tick(-(1000/config.fps))
        ## check for game 

    def render(self, surf, offset=(0, 0)):
        offset_pos = self.pos + offset
        pygame.draw.rect(surf, colors.BLUE_1, (offset_pos, (self.OUTTER_WIDTH, self.OUTTER_HEIGHT)))
        inner_width = max(0,(self.OUTTER_WIDTH-self.MARGIN*2)*self.time/TimeBar.MAX_TIMEMS)
        pygame.draw.rect(surf, colors.WHITE_1, ((offset_pos.x+self.MARGIN, offset_pos.y+self.MARGIN), (inner_width, self.OUTTER_HEIGHT-self.MARGIN*2)))