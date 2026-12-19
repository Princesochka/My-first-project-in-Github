import pygame
import random
from settings import *

class Cube:
    def __init__(self):
        self.x = -SIZE
        self.y = random.randint(0, HEIGHT//SIZE)
        self.size = SIZE
        self.speed = DIFFICULT

    def movement(self):
        self.x += self.speed
        if self.y > HEIGHT:
            return 'self destruction'

    def draw(self, sc):
        pygame.draw.rect(sc, 'red', (self.x, self.y * SIZE, self.size, self.size))