import pygame
from . import config
from . import colors

class TimeBar():
    MAX_TIMEMS = 10000
    OUTTER_WIDTH = config.GAME_SIZE_WIDTH - 2*4*2
    OUTTER_HEIGHT = 16
    MARGIN = 2
    HITTARGT_AMOUNTMS = 1000
    HITTARGT_AMOUNTMS_REDUCED = 200
    MISSTARGT_AMOUNTMS = -1000
    COYOTE_TMMEMS = 300

    def __init__(self, game):
        self.time = TimeBar.MAX_TIMEMS
        self.game = game
        self.pos = pygame.Vector2(8, 8)
        self.fill_percent = 1.0
        self.tick_disabled = False
        self.auto_tick_disabled = False
        self.game_over_triggered = False

    def tick(self, dtms):

        if self.tick_disabled == True:
            return
        if (self.time > -self.COYOTE_TMMEMS):
            self.time = min(self.time + dtms, TimeBar.MAX_TIMEMS)
        if (self.time < -self.COYOTE_TMMEMS):
            self.time = -self.COYOTE_TMMEMS

    def update(self):
        self.fill_percent = self.time / TimeBar.MAX_TIMEMS 
        
        if (self.auto_tick_disabled == False):
            self.tick(-(1000/config.fps))

        ## check for game over
        if self.game_over_triggered == False:
            if (self.time <= 0 - self.COYOTE_TMMEMS):
                self.game.on_game_over()
                self.game_over_triggered = True

    def render(self, surf, offset=(0, 0)):
        inner_color = colors.WHITE_1
        if self.fill_percent < 0.44:
            inner_color = colors.ORANGE_1
        if self.fill_percent < 0.21:
            inner_color = colors.RED_1
        
        offset_pos = self.pos + offset
        pygame.draw.rect(surf, colors.BLUE_1, (offset_pos, (self.OUTTER_WIDTH, self.OUTTER_HEIGHT)))
        inner_width = max(1,(self.OUTTER_WIDTH-self.MARGIN*2)*self.fill_percent)
        pygame.draw.rect(surf, inner_color, ((offset_pos.x+self.MARGIN, offset_pos.y+self.MARGIN), (inner_width, self.OUTTER_HEIGHT-self.MARGIN*2)))
