import pygame
from settings import * 
class Bullet(object):
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vel = 15 
        
        # Scale the original bullet image to the specified dimensions (width, height)
        if images_loaded and BULLET_IMG: # Check if the image was loaded successfully
            self.image = pygame.transform.scale(BULLET_IMG, (self.width, self.height))
        else:
            self.image = None # In case of error, we have no image
            print("Error: Bullet image was not loaded!")

        self.hitbox = (self.x, self.y, self.width, self.height)

    def draw(self, win):
        win.blit(self.image, (self.x, self.y))
        
    def move(self):
        self.x += self.vel
        self.hitbox = (self.x, self.y, self.width, self.height) # Update the hitbox upon movement