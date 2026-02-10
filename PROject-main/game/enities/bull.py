from spritePro import Sprite
import spritePro 
import animation


class Bull(Sprite):
    def __init__(self, pos, target,):
        super().__init__(
            sprite = 'bull_atack6.png',
            pos = pos,
            size = (80, 69),
            speed = 2
        )
        self.walk_r,self.walk_l, self.attack_r, self.attack_l = animation.walk_bull()

        self.animation = {
            'run_right': self.walk_r,
            'run_left': self.walk_l,

            'attack_right': self.attack_r,
            'attack_left': self.attack_l,

            'stand_r': self.attack_r[5],
            'stand_l': self.attack_l[5]
        }
        
        self.state = 'stand_r'
        self.last_anim = 'stand_r'

        self.anim_kadr = 0
        self.anim_timer = 0
        self.anim_speed = 0.25

        self.image = self.attack_l[5]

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
