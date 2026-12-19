from objects.cube import Cube
from objects.cube_whithout_gravitation import Cube_W_G

class Cube_Control:
    def __init__(self):
        self.time = 0
        self.cubes = [Cube()]
        self.cubes_w_g = [Cube_W_G(400, 400), Cube_W_G(350, 400)]

    def cube_work(self, sc):
        self.time += 1
        if self.time % 120 == 0:
            self.cubes.append(Cube())
        for e, i in enumerate(self.cubes):
            if i.movement() == 'self destruction':
                self.cubes.pop(e)

        if self.cubes_w_g != []:
            for i in self.cubes_w_g:
                i.draw(sc)

        for i in self.cubes:
            i.draw(sc)