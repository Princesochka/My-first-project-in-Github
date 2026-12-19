import pygame
import random
from settings import *

class Cube_W_G:
    def __init__(self, x, y):
        self.x = x / SIZE
        self.y = y
        self.size = SIZE
        self.speed = DIFFICULT

    def draw(self, sc):
        pygame.draw.rect(sc, 'blue', (self.x * SIZE, self.y, self.size, self.size))