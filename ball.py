from pico2d import *

import game_world


class Ball:
    image=None

    def __init__(self,x=400,y=300,velocity_x=1,velocity_y=1):
        if not Ball.image:
            Ball.image = load_image('ball21x21.png')
        self.x, self.y, self.velocity_x, self.velocity_y = x, y, velocity_x, velocity_y

    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        self.x += self.velocity_x
        #self.y += self.velocity_y
        #if self.y<70:
        #    self.y=140-self.y
        #    self.velocity_x *= 0.9
        #    self.velocity_y *= -0.9
        if self.x>=800 or self.x<=-21:
            game_world.remove_object(self)
        self.velocity_y-=1