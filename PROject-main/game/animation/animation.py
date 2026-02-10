from turtle import right
import pygame

def walk_player():
    right_walk_player = [
        pygame.transform.scale(
            pygame.image.load(f"SpriteSheet/dibil{i}.png").convert_alpha(),  
            (80, 75)                                        
        )
        for i in range(1, 24)  
    ]
    left_walk_player = [pygame.transform.flip(img, True, False) for img in right_walk_player]
    return right_walk_player, left_walk_player




def walk_monster():
    right_walk_monster = [
        pygame.transform.scale(
            pygame.image.load(f"SpriteSheet_monster/monster_right{i}.png").convert_alpha(),  
            (75, 70)                                        
        )
        for i in range(1, 10)  
    ]
    left_walk_monster = [pygame.transform.flip(img, True, False) for img in right_walk_monster]


    right_atack_monster = [
        pygame.transform.scale(
            pygame.image.load(f'SpriteSheet_monster/Monster_ataka{i}.png').convert_alpha(),
            (75, 70) 
        )
        for i in range (1,10)
    ]
    left_atack_monster = [pygame.transform.flip(img, True, False) for img in right_atack_monster]
    return right_walk_monster, left_walk_monster, right_atack_monster, left_atack_monster


def walk_ataka_player_sfera():
    walk_ataka_player = [
        pygame.transform.scale(
            pygame.image.load(f'Images/bullet_sfera{i}.png').convert_alpha(),
            (25, 25) 
        )
        for i in range (1,4)
    ]
    return walk_ataka_player 

#######################################
def walk_bull():
    right_walk_bull = [
        pygame.transform.scale(
            pygame.image.load(f"Bull_run/bull_run{i}.png").convert_alpha(),  
            (80, 53)                                        
        )
        for i in range(1, 7)  
    ]
    left_walk_bull = [pygame.transform.flip(img, True, False) for img in right_walk_bull]


    right_walk_atack_bull = [
        pygame.transform.scale(
            pygame.image.load(f'Bull_atack/bull_atack{i}.png').convert_alpha(),
            (71, 69) 
        )
        for i in range (1, 7)
    ]
    left_walk_atack_bull = [pygame.transform.flip(img, True, False) for img in right_walk_atack_bull]
    return right_walk_bull, left_walk_bull, right_walk_atack_bull, left_walk_atack_bull
