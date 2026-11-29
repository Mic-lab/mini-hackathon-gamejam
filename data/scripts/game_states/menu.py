from .state import State
from ..mgl import shader_handler
from ..import utils
from ..button import Button
from ..font import fonts
from ..import animation
from ..entity import Entity, PhysicsEntity
from ..timer import Timer
from ..particle import Particle, ParticleGenerator
from .. import sfx
from .. import screen, config
from .. import colors
import random
import pygame

class Menu(State):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        def get_rect(i):
            return pygame.Rect(20, 30+i*40, 110, 20) 
        self.buttons = {
            'game': Button(get_rect(0), 'Play', 'basic'),
            'scale': Button(get_rect(1), f'Window Scale', 'basic'),
            # 'fullscreen': Button(get_rect(2), f'Fullscreen', 'basic')
        }

        self.timer = Timer(20, done=True)
        self.particle_gens = []

        if self.handler.run_data:
            time_alive = round(self.handler.run_data['time'], 2)
            text = f'Alive for {time_alive} s'
            if self.handler.run_data.get('win'):
                text += '\nYOU WIN!!! Thanks for playing'
            self.text = fonts['basic'].get_surf(text, color=(0, 150, 200))
        else:
            self.text = fonts['basic'].get_surf('', color=(0, 150, 200))

        # Shader -------------------------
        shader_handler.vars['curvature'] = 0

    def sub_update(self):

        if self.inputs['pressed'].get('mouse3'):
            self.timer.reset()

        self.game_surf.fill((20, 40, 25))

        if self.inputs['pressed'].get('mouse1') and 0:

            # Example on how to overwrite the particle
            a = random.randint(0, 359)
            def particle_creator():
                base_particle = ParticleGenerator.TEMPLATES['smoke']['base_particle']()
                base_particle.vel = pygame.Vector2(0, random.uniform(1, 2))
                base_particle.vel.rotate_ip(a)
                return base_particle
            self.particle_gens.append(
                    ParticleGenerator.from_template(
                        self.inputs['game_mouse_pos'],
                        'smoke',
                        base_particle=particle_creator))

        self.particle_gens = ParticleGenerator.update_generators(self.particle_gens)
        for particle_gen in self.particle_gens:
            particle_gen.render(self.game_surf)

        self.game_surf.set_at(self.inputs['game_mouse_pos'], ( 255, 0, 0))

        # Update Buttons
        for key, btn in self.buttons.items():
            btn.update(self.inputs)
            btn.render(self.game_surf)

            if btn.clicked:
                if key == 'game':
                    self.handler.transition_to(self.handler.states.Game)
                elif key == 'scale':
                    config.scale = (config.scale + 1) % 5
                    if config.scale == 0: config.scale = 1
                    config.screen_size = config.scale*config.GAME_SIZE[0], config.scale*config.GAME_SIZE[1]
                    screen.create_screen()
                    shader_handler.ctx.viewport = (0, 0, config.screen_size[0], config.screen_size[1])
                    # btn.text = f'Window Scale ({config.scale}x)'
                elif key == 'fullscreen':

                    if pygame.display.is_fullscreen():
                        config.scale = 2
                        config.screen_size = pygame.Vector2(config.GAME_SIZE)*config.scale
                        self.handler.set_canvas_size(config.GAME_SIZE)

                        screen.create_screen()
                        shader_handler.ctx.viewport = (0, 0, *config.screen_size)
                        
                        self.buttons['scale'].enable()
                        # self.buttons['scale'].text = f'Window Scale ({config.scale}x)'

                    else:
                        # desktop_size = pygame.display.get_desktop_sizes()[0]
                        # ^ There's also this but not sure how this works for dual monitor setup:
                        pygame.display.toggle_fullscreen()
                        desktop_size = pygame.display.get_window_size()

                        resize_scale, new_canvas_size = utils.pan_game_surf(
                                self.handler.canvas.get_size(),
                                config.GAME_RATIO,
                                desktop_size,
                                desktop_size[0]/desktop_size[1])
                        
                        self.handler.set_canvas_size(new_canvas_size)
                        config.scale = resize_scale
                        config.screen_size = desktop_size
                        screen.create_screen()

                        pygame.display.toggle_fullscreen()
                        shader_handler.ctx.viewport = (0, 0, *config.screen_size)

                        self.buttons['scale'].disable()

        self.game_surf.blit(self.text, (150, 20))

        text = [f'{round(self.handler.clock.get_fps())} fps',
                ]

        self.game_surf.blit(fonts['basic'].get_surf('\n'.join(text)), (0, 0))

        # shader_handler.vars['caTimer'] = 1-self.timer.ratio ** 0.5

        self.timer.update()
