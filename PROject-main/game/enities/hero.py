import pygame
from spritePro import Sprite
import animation

SCREEN_W, SCREEN_H = 1000, 700 

class Player(Sprite):
    def __init__(self, health):
        self.walk_r, self.walk_l = animation.walk_player()  
        super().__init__(
            sprite = self.walk_r[7],
            size = (80, 75),
            pos = (SCREEN_W // 2, SCREEN_H // 2),
            speed = 7
        )
        self.animation = {
            'run_right' : self.walk_r,
            'run_left' : self.walk_l,
            'stand_r' : self.walk_r[7],
            'stand_l' : self.walk_l[7]
        }
        self.auto_flip = True
        self.state = 'stand_r'
        self.last_state = 'r'
        self.anim_speed = 1
        self.anim_timer = 0
        self.anim_kadr = 0
        self.health = health             


    def update(self, dt):
        self.handle_keyboard_input(
            up_key = pygame.K_w,
            down_key = pygame.K_s,
            left_key = pygame.K_a,
            right_key = pygame.K_d 
        )

        if self.velocity.x != 0 or self.velocity.y != 0:
            if self.velocity.x > 0:
                self.state = 'run_right'
                self.last_state = 'r'
            else:
                self.state = 'run_left'
                self.last_state = 'l'
        else:
            if self.last_state == 'r':
                self.state = 'stand_r'
            else:
                self.state = 'stand_l'

        self.animate()

        super().update(dt)

    
    def animate(self):
        if 'run' in self.state:
            self.anim_timer += self.anim_speed
            if self.anim_timer >= 1:
                self.anim_timer = 0
                self.anim_kadr = (self.anim_kadr + 1) % len(self.walk_r)
                if self.state == "run_right":
                    self.image = self.walk_r[self.anim_kadr]
                else:
                    self.image = self.walk_l[self.anim_kadr]
        else:
            if self.last_state == 'r':
                self.state = 'stand_r'
            else:
                self.state = 'stand_l'




        

        








































"""



player_aim_count = 0

'''
class Player(Sprite):
    def __init__(self, pos):
        super().__init__(
            walk.walk_right[7], 
            (181, 174),
            (player_x, player_y),
            pos,                        
            5
        )

        self.auto_flip = True
        self.animations = {
            'stand': walk.walk_right[7], 
            'run': walk.walk_right,          
        }
        self.state = 'stand'
        self.anim_kadr = 0
        self.anim_timer = 0
        self.anim_speed = 0.25


    def update(self):
        self.veloсity_1 = self.velocity.x
        self.velocity_2 = self.velocity.y

        self.handle_keyboard_input(
            left_key=pygame.K_a,
            right_key=pygame.K_d,
            up_key=pygame.K_w,
            down_key=pygame.K_s
        )

        if self.velocity.x != 0 or self.velocity.y != 0:
            self.state = "run"
        else:
            self.state = "stand"

        self.update_anim()

        super().update()

    
    def update_anim(self):
        if self.state == 'run':
            self.anim_timer += self.anim_speed
            if self.anim_timer >= 1:
                self.anim_timer = 0
                self.anim_kadr = (self.anim_kadr + 1) % 23

                self.image = walk.walk_right[self.anim_kadr]

        else:
            self.image = walk.walk_right[7]
            self.anim_timer = 0
'''
screen_width, screen_hidth = 1000, 700

class Player(Sprite):
    def __init__(self, health):
        super().__init__(animation.walk_right_player[7],
                        (80, 75), #181, 174
                        pos = (screen_width//2,screen_hidth //2),
                        speed = 5)
        
        self.auto_flip = True

        self.animation = {
            'run_right' : [img.convert_alpha() for img in animation.walk_right_player],
            'run_left' : [img.convert_alpha() for img in animation.walk_left_player],
            'stand_r' : animation.walk_right_player[7].convert_alpha(),
            'stand_l' : animation.walk_left_player[7].convert_alpha()
        }


        self.state = 'stand_r'

        self.anim_kadr = 0
        self.anim_timer = 0
        self.anim_speed = 0.5

        self.last_anim = 'r'
        self.sprite_sheets = len(animation.walk_right_player)

        self.health = health 



    def update(self, dt):
        self.handle_keyboard_input(
            up_key = pygame.K_w,
            down_key = pygame.K_s,
            left_key = pygame.K_a,
            right_key = pygame.K_d
        )

        self.velocity_x = self.velocity.x
        self.velocity_y = self.velocity.y

        if self.velocity_x > 0:
            self.state = 'run_right'
            self.last_anim = 'r'
        elif self.velocity_x < 0:
            self.state = 'run_left'
            self.last_anim = 'l'
        else:
            if self.last_anim == 'r':
                self.state = 'stand_r'
            if self.last_anim == 'l':
                self.state = 'stand_l'

        self.update_anim()
        super().update(dt)



    def update_anim(self):

        self.all_sprite_sheet = self.sprite_sheets 

        if self.state == 'run_right' or self.state == 'run_left':
            self.anim_timer += self.anim_speed
            if self.anim_timer >= 1:
                self.anim_timer = 0
                self.anim_kadr = (self.anim_kadr + 1)  % self.sprite_sheets 
                if self.state == 'run_right':
                    self.image = animation.walk_right_player[self.anim_kadr]
                else:
                    self.image = animation.walk_left_player[self.anim_kadr]
                
        else:
            if self.state == 'stand_r':
                self.image = animation.walk_right_player[7]
            else:
                self.image = animation.walk_left_player[7]




        

        

            
"""