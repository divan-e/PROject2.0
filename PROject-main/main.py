import pygame
import spritePro as s 
from hero import Player
import wall
from enemy import Enemy
# from bull import Bull
import door
import bullet

s.init()

GAME_ACTIVE = 0
GAME_WIN = 1
GAME_LOSE = 2
GAME_MENU = 3
game_state = GAME_ACTIVE

SCREEN= s.get_screen((1000, 700), 'PROject Aisek', 'Images/sfera.png')

background = s.Sprite('Images/start_fon.webp', (1000, 700), (500, 350))
player = Player(100)

walls = [
        wall.Wall((0, 0), (105, 700)),
        wall.Wall((0, 0), (450, 110)),
        wall.Wall((550, 0), (400, 110)),
        wall.Wall((900, 0), (150, 300)),
        wall.Wall((900, 400), (150, 300)),
        wall.Wall((0, 570), (450, 150)),
        wall.Wall((550, 570), (400, 150)),
    ]

doors = [
    door.Door((500, 50)),
    door.Door((950, 350)),
    door.Door((500, 650))
]

bullets = []

player.set_collision_targets(walls + doors)
vrag = Enemy((400, 400), (75, 70), player)
# bull_enemy = Bull((400, 600), player)

player_pos = player.get_position()


vrag_alive = True
running = True
while running:


    for event in s.events:
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False

        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 or event.button == 3:
                player_pos = player.get_position()
                target = event.pos
                
                sfera = bullet.Bullet(player_pos, target, )


                bullets.append(sfera)


    if bullets:
        for bs in bullets:
            bs.move_towards(bs.target, )
            
            if vrag_alive:
                if bs.distance_to(vrag) < 40:
                    bs.kill()
                    vrag_alive = False
                    vrag.kill()
                    vrag.stop()
                    bullets.remove(bs)
                    continue

            if bs.distance_to(bs.target) <= 0:
                bs.kill()
                bullets.remove(bs)
                continue

    
    # bull_enemy.move_towards(player.get_position())

    if vrag_alive:
        vrag.move_towards(player.get_position(), vrag.speed)

        if vrag.distance_to(player) < 73:
            print('-1 HP')
            if player.health >= 0:
                player.health -= 1
                print('-1 HP')
            else:
                print('ты проиграл')

    s.update()    



    


    
        
        
                    

# if i.forward_to(vrag):
            #     bullets.remove(i)
            #     continue

# for i in range(5):
#     if i == 2:
#         continue  # Пропустит итерацию когда i=2
#     print(i)



"""      new_bullet = bullet.Bullet('Images/bullet.png', player_pos)
        
        new_bullet.move_towards(vrag.get_position(), 12)

        bullets.append(new_bullet)

        for bullets_obj in bullets[]:
            if bullets_obj.set
                vrag.stop()
                bullets.remove(bullets_obj)
"""














        # bullets.append(sfera = bullet.Bullet('Images/bullet.png', player_pos)),
        # for i in bullets:

      



#    if sfera.set_collision_targets(vrag.rect):
#        vrag.stop()



            # if event.type == pygame.MOUSEBUTTONDOWN:
            #     bullets.append(bullet.Bullet()"""