from spritePro import Sprite
import spritePro 
import animation


class Enemy(Sprite):
    def __init__(self, pos, size, target,):
        super().__init__(
            sprite = 'SpriteSheet_monster/Monster_ataka1.png',
            pos = pos,
            size = size,
            speed = 1.7
        )
        self.walk_r,self.walk_l, self.attack_r, self.attack_l = animation.walk_monster()

        self.animation = {
            'run_right': self.walk_r,
            'run_left': self.walk_l,

            'attack_right': self.attack_r,
            'attack_left': self.attack_l,

            'stand_r': self.walk_r[0],
            'stand_l': self.walk_l[0]
        }
        
        self.state = 'stand_r'
        self.last_anim = 'stand_r'

        self.anim_kadr = 0
        self.anim_timer = 0
        self.anim_speed = 0.25

        self.image = self.walk_r[0]

        self.target = target
        self.distance_to_target = self.distance_to(self.target)

        self.is_attacking = False
        self.attack_complete = False

    def update(self, dt):
        self.distance_to_target = self.distance_to(self.target)
        
        if self.attack_complete:
            self.is_attacking = False
            self.attack_complete = False
            
        if self.distance_to_target < 85 and not self.is_attacking:
            self.is_attacking = True
            self.stop()

        if self.is_attacking:
            if self.velocity.x > 0 or self.last_anim == 'stand_r':            
                self.state = 'attack_right'
                self.last_anim = 'stand_r'
            else:
                self.state = 'attack_left'
                self.last_anim = 'stand_l'
        elif self.velocity.x > 0:
            self.state = 'run_right'
            self.last_anim = 'stand_r'
        elif self.velocity.x < 0:
            self.state = 'run_left'
            self.last_anim = 'stand_l'
        else:
            self.state = 'stand_r' if self.last_anim == 'stand_r' else 'stand_l'

        self.update_anim()
        super().update(dt)
        
    def update_anim(self):
        if self.state in ['attack_right', 'attack_left']:
            self.anim_timer += self.anim_speed
            if self.anim_timer >= 1:
                self.anim_timer = 0
                self.anim_kadr = (self.anim_kadr + 1) % len(self.attack_r)
                
                if self.state == 'attack_right':
                    self.image = self.attack_r[self.anim_kadr]
                else:
                    self.image = self.attack_l[self.anim_kadr]
                    
                if self.anim_kadr == len(self.attack_r) - 1:
                    self.attack_complete = True
                    self.anim_kadr = 0
                    
        elif self.state in ['run_right', 'run_left']:
            self.anim_timer += self.anim_speed
            if self.anim_timer >= 1:
                self.anim_timer = 0
                self.anim_kadr = (self.anim_kadr + 1) % len(self.walk_r)
                
                if self.state == 'run_right':
                    self.image = self.walk_r[self.anim_kadr]
                else:
                    self.image = self.walk_l[self.anim_kadr]
                    
        else:
            self.anim_kadr = 0
            self.anim_timer = 0
            
            if self.state == 'stand_r':
                self.image = self.walk_r[0]
            else:
                self.image = self.walk_l[0]        
















































'''
class Enemy(Sprite):
    def __init__(self, pos, size, target):
        super().__init__(
            sprite='Images/monster_stop.png',
            pos=pos,
            size=size,
            speed=1.7,
        )
        self.auto_flip = True

        self.walk_right_monster = [img.convert_alpha() for img in animation.right_walk_player]
        self.walk_left_monster = [img.convert_alpha() for img in animation.walk_left_monster]
        self.stop_monster_right = animation.stop_monster_right.convert_alpha()
        self.stop_monster_left = animation.stop_monster_left.convert_alpha()

        self.animation = {
                'run_right' : [img.convert_alpha() for img in animation.walk_right_monster],
                'run_left' : [img.convert_alpha() for img in animation.walk_left_monster],

                'atack_right' : [img.convert_alpha() for img in animation.atack_right_monster],
                'atack_left' : [img.convert_alpha() for img in animation.atack_left_monster],

                'stand_r' : animation.stop_monster_right.convert_alpha(),
                'stand_l' : animation.stop_monster_left.convert_alpha()
            }
        
        self.state = 'stand_r'
        self.last_anim = 'stand_r'

        self.anim_kadr = 0
        self.anim_timer = 0
        self.anim_speed = 0.25

        self.image = self.stop_monster_right

        self.sprite_sheets_walk = len(animation.walk_right_monster) 
        self.sprite_sheets_atack = len(animation.atack_right_monster) 

        self.target = target
        self.distance_to_target = self.distance_to(self.target)

        self.is_attacking = False
        self.attack_complete = False
        self.attack_frames = len(animation.atack_right_monster)

    def update(self, dt):
        self.velocity_x = self.velocity.x
        self.velocity_y = self.velocity.y
        
        self.distance_to_target = self.distance_to(self.target)
        
        # Если атака завершена, сразу сбрасываем все флаги атаки
        if self.attack_complete:
            self.is_attacking = False
            self.attack_complete = False
            # Восстанавливаем движение - меняем состояние на ходьбу
            if self.last_anim == 'stand_r':
                self.state = 'run_right'
            else:
                self.state = 'run_left'
            
        # Начинаем атаку только если не атакуем и цель близко
        if self.distance_to_target < 85 and not self.is_attacking:
            self.is_attacking = True
            # Останавливаемся для атаки
            self.stop()

        # Если атакуем, устанавливаем состояние атаки
        if self.is_attacking:
            if self.velocity_x > 0 or self.last_anim == 'stand_r':            
                self.state = 'atack_right'
                self.last_anim = 'stand_r'
            else:
                self.state = 'atack_left'
                self.last_anim = 'stand_l'
        # Если не атакуем, проверяем движение
        elif self.velocity_x > 0:
            self.state = 'run_right'
            self.last_anim = 'stand_r'
        elif self.velocity_x < 0:
            self.state = 'run_left'
            self.last_anim = 'stand_l'
        else:
            # Если стоим на месте
            self.state = 'stand_r' if self.last_anim == 'stand_r' else 'stand_l'

        self.update_anim()
        super().update(dt)
        
   
    def update_anim(self):
        # Анимация атаки
        if self.is_attacking:
            if self.state == 'atack_right':
                self.anim_timer += self.anim_speed
                if self.anim_timer >= 1:
                    self.anim_timer = 0
                    self.anim_kadr = (self.anim_kadr + 1) % self.sprite_sheets_atack
                    self.image = animation.atack_right_monster[self.anim_kadr]
                    # Если дошли до последнего кадра атаки
                    if self.anim_kadr == 8:  # 8 потому что индекс с 0
                        self.attack_complete = True
                        self.anim_kadr = 0
                        # Восстанавливаем движение сразу
                        self.velocity_x = 4.5
                        self.velocity_y = 1.7
                        
            elif self.state == 'atack_left':
                self.anim_timer += self.anim_speed
                if self.anim_timer >= 1:
                    self.anim_timer = 0
                    self.anim_kadr = (self.anim_kadr + 1) % self.sprite_sheets_atack
                    self.image = animation.atack_left_monster[self.anim_kadr]
                    # Если дошли до последнего кадра атаки
                    if self.anim_kadr == 8:  # 8 потому что индекс с 0
                        self.attack_complete = True
                        self.anim_kadr = 0
                        # Восстанавливаем движение сразу
                        self.velocity_x = -1.5
                        self.velocity_y = 1.7
                        
        # Анимация ходьбы
        elif self.state == 'run_right' or self.state == 'run_left':
            self.anim_timer += self.anim_speed
            if self.anim_timer >= 1:
                self.anim_timer = 0
                self.anim_kadr = (self.anim_kadr + 1) % self.sprite_sheets_walk
                if self.state == 'run_right':
                    self.image = animation.walk_right_monster[self.anim_kadr]
                else:
                    self.image = animation.walk_left_monster[self.anim_kadr]
                    
        # Анимация покоя
        elif self.state == 'stand_r' or self.state == 'stand_l':
            self.anim_kadr = 0
            self.anim_timer = 0
            if self.state == 'stand_r':
                self.image = animation.stop_monster_right
            else:
                self.image = animation.stop_monster_left

        #         self.state = 'stand_r'

        

        # self.last_anim = 'stand_r'

        # self.image = self.stop_monster_right

        # self.sprite_sheets = len(animation.walk_right_monster) 

        # self.target = target

        # self.is_attacking = False
        # self.attack_frames = len(animation.atack_right_monster)

# self.anim_kadr = 0
        # self.anim_timer = 0
        # self.anim_speed = 0.25

"""            if self.state = 'atack_right' or self.state = 'atack_left':
                self.anim_timer += self.anim_speed
                self.speed = 0
                if self.anim_timer >= 1:
                    self.anim_timer = 0
                    self.anim_kadr = (self.anim_kadr + 1)  % self.sprite_sheets       
                    if self.state == 'atack_right':
                        self.image = animation.atack_right_monster[self.anim_kadr]
                        
                    else:
                        self.state = animation.atack_left_monster[self.anim_kadr]      """



    #def atack(self):
        

    


        
    

# self.animation = {
#                 'run_right' : [img.convert_alpha() for img in walk.walk_right_monster],
#                 'run_left' : [img.convert_alpha() for img in walk.walk_left_monster],
#                 'stand_r' : walk.stop_monster_right.convert_alpha(),
#                 'stand_l' : walk.stop_monster_left.convert_alpha()
#             }
        
#         self.state = 'stand_r'

#         self.anim_kadr = 0
#         self.anim_timer = 0
#         self.anim_speed = 0.25

#         self.last_anim = 'r'
        


   

        # if self.enemy.rect.colliderect(self.player.rect):
    '''