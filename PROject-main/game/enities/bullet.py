from spritePro import Sprite
import animation
import pygame

class Bullet(Sprite):
    def __init__(self, start_pos, target, ):
        self.walk_atack = animation.walk_ataka_player_sfera()
        self.image = self.walk_atack[0]
        super().__init__(
            sprite = self.image,                                                       
            pos = start_pos,
            speed = 12,
            size = (25,25)
        )
        #self.image.fill((255, 200, 0))
        
        self.auto_flip = True
        self.target = target 
        self.anim_speed = 0.5
        self.anim_timer = 0
        self.anim_kadr = 0
        
        #self.player_pos = self.pos
        
    def update(self, dt):
        self.atack_anim()
        # self.mouse_button = ataka_hero()
        super().update(dt)

    
    def atack_anim(self):
        self.anim_timer += self.anim_speed 
        
        if self.anim_timer >= 1:
                self.anim_timer = 0
                self.anim_kadr = (self.anim_kadr + 1) % len(self.walk_atack)
                self.image = self.walk_atack[self.anim_kadr]
                if hasattr(self, 'sprite'):
                    self.sprite = self.image

    






# взаимодействие мыши после атаки

    # def ataka_hero(self):
    #     if self.key[pygame.MOUSEBUTTONDOWN] and self.new_ataka == True and self.target == False:
    #         self.target = pygame.mouse.get_pos()
    #         self.new_ataka = False
    #         screen.blit(self.sprite, self.player_pos)
    #         self.move_towards(self.target, self.speed)
            
                


    

        
