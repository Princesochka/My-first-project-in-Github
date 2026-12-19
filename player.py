import pygame
from settings import *

class Player:
    def __init__(self):
        self.x = WIDTH//2
        self.y = HEIGHT//2
        self.size = SIZE
        self.speed = SPEED
        self.speed_y = 0
        self.speed_x = 0

    def draw(self, sc):
        pygame.draw.rect(sc, (0, 0, 0),
                         (self.x - self.size/2, self.y - self.size/2, self.size, self.size))

    def movement(self, cubes, cubes_w_g):
        self.speed_y += 0.1
        self.y += self.speed_y
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.speed_x -= 1
        elif keys[pygame.K_d]:
            self.speed_x += 1
        # elif keys[pygame.K_w]:
        #     pass
        # elif keys[pygame.K_s]:
        #     pass
        elif self.speed_x < 0:
            self.speed_x += 0.5
        elif self.speed_x > 0:
            self.speed_x -= 0.5

        if (self.speed_x**2)**0.5 < 1:
            self.speed_x = 0


        if self.speed_x > 6:
            self.speed_x = 6
        elif self.speed_x < -6:
            self.speed_x = -6
        self.x += self.speed_x
        self.x += self.speed_x
        a_rect = pygame.Rect(self.x - self.size/2, self.y + self.size/2 - 10, self.size, 10)
        for i in cubes:
            b_rect = pygame.Rect(i.x, i.y * i.size, i.size, 1)
            if a_rect.colliderect(b_rect) and self.speed_y > 0:
                self.speed_y = -self.speed

        for i in cubes_w_g:
            b_rect = pygame.Rect(i.x * i.size, i.y, i.size, 1)
            if a_rect.colliderect(b_rect) and self.speed_y > 0:
                self.speed_y = -self.speed

        if self.y - self.size / 2 < 0:
            self.speed_y = (self.speed_y**2)**0.5

        if self.y + self.size / 2 > HEIGHT:
            self.speed_y = -(self.speed_y**2)**0.5
