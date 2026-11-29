import pygame
import time
from .state import State
# from .menu import Menu
from ..mgl import shader_handler
from ..button import Button
from ..font import fonts
from ..spawn_manager import SpawnManager
from ..gift_manager import GiftManager
from ..station import Station
from ..timebar import TimeBar
from ..particle import ParticleGenerator
from ..animation import Animation
import random
from .. import colors
from .. import config
from .. import sfx
from ..boss import Boss
from ..timer import Timer

class Game(State):

    BOSS_TRANSITION_START = config.fps * 40


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        rects = [pygame.Rect(30, 30+i*30, 80, 20) for i in range(4)]
        self.buttons = {
            # 'menu': Button(rects[0], 'back', 'basic'),
        }
        sfx.play_music('song.wav', -1)

        self.particle_gens = []

        ## initialization
        self.spawn_manager = SpawnManager(self)
        self.gift_manager = GiftManager(self)
        self.station = Station(self)
        self.cam_offset = pygame.Vector2(0, 0)
        self.timebar = TimeBar(self)
        self.alive_timer_start = time.time()
        self.flashing_texts = []
        self.bossTransitionTimerStart = Timer(self.BOSS_TRANSITION_START)
        self.bossTransitionAutoTickEndTimer = Timer(self.bossTransitionTimerStart.duration + 2 * config.fps)
        self.barRefilTransitionTimerStart = Timer(self.bossTransitionAutoTickEndTimer.duration + config.fps * 3)
        self.barRefilTransitionTimerEnd = Timer(self.barRefilTransitionTimerStart.duration + config.fps * 2)
        self.bossTransitionTimerEnd = Timer(self.barRefilTransitionTimerEnd.duration + config.fps * 1)
        self.boss = None
        # 0 = boss start, 1 = boss end
        self.transitionFlags = [False, False, False, False, False]
        self.disable_missed = False

    def on_boss_dead(self):
        self.handler.run_data['win'] = True
        pygame.mixer.music.stop()
        self.handler.run_data['time'] = time.time() - self.alive_timer_start
        self.handler.transition_to(self.handler.states.Menu)

    def spawn_boss(self):
        sfx.play_music('boss.wav', -1)
        self.boss = Boss(self, (100, 100))

    def sub_update(self):
        # Update -------------------------
        collisions = []
        self.station.update(self.inputs, collisions=collisions)
        self.spawn_manager.update()
        self.gift_manager.update()
        self.timebar.update()
        self.bossTransitionTimerStart.update()
        self.bossTransitionTimerEnd.update()
        self.barRefilTransitionTimerStart.update()
        self.barRefilTransitionTimerEnd.update()
        self.bossTransitionAutoTickEndTimer.update()

        if (self.bossTransitionTimerStart.done):
            self.on_boss_transition_start()

        if (self.bossTransitionTimerEnd.done):
            self.on_boss_transition_end()

        if (self.barRefilTransitionTimerStart.done):
            self.on_bar_refill_start()

        if (self.barRefilTransitionTimerEnd.done):
            self.on_bar_refill_end()

        if (self.bossTransitionAutoTickEndTimer.done):
            self.on_auto_tick_end()

        if (self.transitionFlags[2] == True and self.transitionFlags[3] == False):
            duration = self.barRefilTransitionTimerEnd.duration - self.barRefilTransitionTimerStart.duration
            tick = self.timebar.MAX_TIMEMS // duration + 1
            self.timebar.tick(tick)

        self.particle_gens = ParticleGenerator.update_generators(self.particle_gens)

        if self.boss:
            self.boss.update([self.station])

        bg = Animation.img_db['bg']
        bg_pos = 0.5*pygame.Vector2(config.GAME_SIZE) - 0.5*pygame.Vector2(bg.get_size())
        self.game_surf.blit(bg, bg_pos + self.cam_offset)

        # Update Buttons
        for key, btn in self.buttons.items():
            btn.update(self.inputs)
            btn.render(self.game_surf)

            if btn.clicked:
                if key == 'menu':
                    self.handler.transition_to(self.handler.states.Menu)

        # self.cam_offset = 0.1*pygame.Vector2(self.inputs['game_mouse_pos'])
        self.cam_offset *= 0.9
        int_offset = pygame.Vector2(int(self.cam_offset[0]), int(self.cam_offset[1]))

        # Render -------------------------
        for particle_gen in self.particle_gens:
            particle_gen.render(self.game_surf, int_offset.copy())

        self.spawn_manager.render(self.game_surf, offset=int_offset.copy())
        self.gift_manager.render(self.game_surf, offset=int_offset.copy())
        self.timebar.render(self.game_surf, offset=self.cam_offset.copy())
        if self.boss: self.boss.render(self.game_surf, offset=int_offset.copy())
        ## Render at the end always
        self.station.render(self.game_surf, offset=int_offset.copy())

        new_flashing_texts = []
        for surf, timer, pos in self.flashing_texts:
            pos[1] -= 1
            pos[0] -= self.spawn_manager.rotation_speed
            surf.set_alpha((1-timer.ratio)*255)
            self.game_surf.blit(surf, pos)
            timer.update()
            if timer.done:
                continue
            new_flashing_texts.append((surf, timer, pos))
        self.flashing_texts = new_flashing_texts

        # Shader -------------------------
        shader_handler.vars['curvature'] = 1
        shader_handler.surfs['perlinNoise'] = Animation.img_db['noise']
        shader_handler.vars['scroll'] = self.spawn_manager.scroll


    def shake_screen(self, intensity):
        v = pygame.Vector2(intensity)
        v.rotate_ip(random.randint(1, 360))
        self.cam_offset += v

    def on_game_over(self):
        pygame.mixer.music.stop()
        self.handler.run_data['time'] = time.time() - self.alive_timer_start
        self.handler.transition_to(self.handler.states.Menu)

    def on_boss_transition_start(self):
        if (self.transitionFlags[0] == True):
            return
        pygame.mixer.music.fadeout(1000)
        self.spawn_manager.disabled = True
        self.transitionFlags[0] = True
        self.disable_missed = True

    def on_boss_transition_end(self):
        if (self.transitionFlags[1] == True):
            return
        self.spawn_manager.disabled = True
        self.spawn_boss()
        self.timebar.auto_tick_disabled = False
        self.transitionFlags[1] = True
        self.disable_missed = False

    def on_bar_refill_start(self):
        self.transitionFlags[2] = True

    def on_bar_refill_end(self):
        self.transitionFlags[3] = True

    def on_auto_tick_end(self):
        if(self.transitionFlags[4] == True):
            return
        self.timebar.auto_tick_disabled = True
        self.transitionFlags[4] = True
