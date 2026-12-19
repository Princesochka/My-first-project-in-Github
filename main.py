import pygame
from settings import *
from player import Player
from cube_control import Cube_Control

sc = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

cube_control = Cube_Control()

player = Player()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    sc.fill((0, 255, 0))
    cube_control.cube_work(sc)
    player.movement(cube_control.cubes, cube_control.cubes_w_g)
    player.draw(sc)


    pygame.display.set_caption(str(clock.get_fps()))
    pygame.display.flip()
    clock.tick(FPS)