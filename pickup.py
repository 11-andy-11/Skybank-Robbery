# pickup.py
import pygame

class Pickup(object):
    # Primim direct imaginea și dimensiunile, nu ne pasă ce tip e
    def __init__(self, x, y, width, height, image):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = image
        self.vel = 5
        self.hitbox = (self.x, self.y, self.width, self.height)

    # Funcția DRAW rămâne aici (e la fel pentru toți)
    def draw(self, win):
        if self.image:
            win.blit(self.image, (self.x, self.y))

    # Funcția MOVE rămâne aici (toți se mișcă la fel spre stânga)
    def move(self):
        self.x -= self.vel
        self.hitbox = (self.x, self.y, self.width, self.height)