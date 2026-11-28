import pygame
from .state import State
# from .menu import Menu
from ..mgl import shader_handler
from ..button import Button
from ..font import fonts
from ..spawn_manager import SpawnManager
from ..gift_manager import GiftManager
from ..station import Station
from ..particle import ParticleGenerator
from ..animation import Animation
from .. import colors

class Game(State):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        rects = [pygame.Rect(30, 30+i*30, 80, 20) for i in range(4)]
        self.buttons = {
            'menu': Button(rects[0], 'back', 'basic'),
        }

        self.particle_gens = []

        ## station initialization
        self.spawn_manager = SpawnManager(self)
        self.gift_manager = GiftManager()
        self.station = Station(self.gift_manager)

    def sub_update(self):

        # Update -------------------------
        self.station.update(inputs=self.inputs)
        self.spawn_manager.update()
        self.gift_manager.update()

        self.particle_gens = ParticleGenerator.update_generators(self.particle_gens)

        # self.game_surf.fill(colors.BG)
        self.game_surf.blit(Animation.img_db['bg'])

        # Update Buttons
        for key, btn in self.buttons.items():
            btn.update(self.inputs)
            btn.render(self.game_surf)

            if btn.clicked:
                if key == 'menu':
                    self.handler.transition_to(self.handler.states.Menu)

        # Render -------------------------
        for particle_gen in self.particle_gens:
            particle_gen.render(self.game_surf)

        self.spawn_manager.render(self.game_surf)
        self.gift_manager.render(self.game_surf)

        ## Render at the end always
        self.station.render(self.game_surf)
        shader_handler.vars['curvature'] = 1