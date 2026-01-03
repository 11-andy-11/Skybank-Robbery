# background.py
import pygame

class Background:
    def __init__(self, image, speed, y=0):
        self.image = image
        self.speed = speed
        self.y = y

        self.width = self.image.get_width()

        # Two copies for seamless scrolling
        self.x1 = 0
        self.x2 = self.width

    def update(self):
        self.x1 -= self.speed
        self.x2 -= self.speed

        # If an image goes completely off screen, move it to the right
        if self.x1 <= -self.width:
            self.x1 = self.x2 + self.width

        if self.x2 <= -self.width:
            self.x2 = self.x1 + self.width

    def draw(self, win):
        win.blit(self.image, (self.x1, self.y))
        win.blit(self.image, (self.x2, self.y))
