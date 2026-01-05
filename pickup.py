# pickup.py
import pygame

class Pickup(object):
    def __init__(self, x, y, width, height, image):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = image
        self.vel = 5
        self.hitbox = (self.x, self.y, self.width, self.height)

    def draw(self, win):
        if self.image:
            win.blit(self.image, (self.x, self.y))

    def move(self):
        self.x -= self.vel
        self.hitbox = (self.x, self.y, self.width, self.height)