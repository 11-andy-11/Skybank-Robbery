# bullet.py
import pygame
from settings import * 
class Bullet(object):
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vel = 15 
        
        # --- SCALARE IMAGINE GLONȚ (NOU) ---
        # Scalăm imaginea originală a glonțului la dimensiunile specificate (width, height)
        if images_loaded and BULLET_IMG: # Verificăm dacă imaginea a fost încărcată cu succes
            self.image = pygame.transform.scale(BULLET_IMG, (self.width, self.height))
        else:
            self.image = None # În caz de eroare, nu avem imagine
            print("Eroare: Imaginea pentru glonț nu a fost încărcată!")

        self.hitbox = (self.x, self.y, self.width, self.height)

    def draw(self, win):
        win.blit(self.image, (self.x, self.y))
        
    def move(self):
        self.x += self.vel
        self.hitbox = (self.x, self.y, self.width, self.height) # Actualizează și hitbox-ul la mișcare