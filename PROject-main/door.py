from spritePro import Sprite
import spritePro as s
import pygame

class Door(Sprite):
    def __init__(self, pos):
        super().__init__(
            pygame.Surface(size=(10, 10)),
            pos = pos,
            anchor= s.Anchor.CENTER
        )
        self.image.fill((0,0,0,0))


    def update(self, screen = None):
        pass
        