import pygame
import os
from settings import *

class Pickup(object):
    def __init__(self, x, y, type, size_type):
        self.x = x
        self.y = y
        self.type = type
        self.size_type = size_type

        # Valori implicite (ca sa nu crape codul)
        self.width = 30
        self.height = 30
        self.vel = 5
        self.value = 0
        self.image = None

        if self.type == 'coin':
            # Configurare în funcție de mărime
            if self.size_type == 'small':
                self.width = 40
                self.height = 40
                self.value = 3
            elif self.size_type == 'medium':
                self.width = 64
                self.height = 64
                self.value = 5
            else:
                self.width = 90
                self.height = 90
                self.value = 7

            self.hitbox = (self.x, self.y, self.width, self.height)

            # Încărcare imagine
            if 'MONEY_BAG_IMG' in globals() and MONEY_BAG_IMG:
                self.image = pygame.transform.scale(MONEY_BAG_IMG, (self.width, self.height))
            else:
                # Fallback
                try:
                    base_img = pygame.image.load(os.path.join(ASSET_DIR, 'money_bag.png'))
                    self.image = pygame.transform.scale(base_img, (self.width, self.height))
                except Exception as e:
                    print(f"Eroare imagine pickup: {e}")
                    self.image = pygame.Surface((self.width, self.height))
                    self.image.fill((255, 215, 0)) # Auriu

        if self.type == 'ammo':
            # Configurare în funcție de mărime
            if self.size_type == 'small':
                self.width = 40
                self.height = 40
                self.value = 3
            elif self.size_type == 'medium':
                self.width = 64
                self.height = 64
                self.value = 5
            else:
                self.width = 90
                self.height = 90
                self.value = 7

            self.hitbox = (self.x, self.y, self.width, self.height)

            # Încărcare imagine
            if 'AMMO_BAG_IMG' in globals() and AMMO_BAG_IMG:
                self.image = pygame.transform.scale(AMMO_BAG_IMG, (self.width, self.height))
            else:
                # Fallback
                try:
                    base_img = pygame.image.load(os.path.join(ASSET_DIR, 'ammo_bag.png'))
                    self.image = pygame.transform.scale(base_img, (self.width, self.height))
                except Exception as e:
                    print(f"Eroare imagine pickup: {e}")
                    self.image = pygame.Surface((self.width, self.height))
                    self.image.fill((255, 215, 0)) # Auriu
        
        if self.type == 'health':
            if self.size_type == 'small':
                self.width = 40
                self.height = 40
                self.value = 10
            elif self.size_type == 'medium':
                self.width = 64
                self.height = 64
                self.value = 25
            else:
                self.width = 90
                self.height = 90
                self.value = 50

            self.hitbox = (self.x, self.y, self.width, self.height)
            
            if 'HEALTH_PACK_IMG' in globals() and HEALTH_PACK_IMG:
                self.image = pygame.transform.scale(HEALTH_PACK_IMG, (self.width, self.height))
            else:
                # Fallback
                try:
                    base_img = pygame.image.load(os.path.join(ASSET_DIR, 'health_pack.png'))
                    self.image = pygame.transform.scale(base_img, (self.width, self.height))
                except Exception as e:
                    print(f"Eroare imagine pickup: {e}")
                    self.image = pygame.Surface((self.width, self.height))
                    self.image.fill((255, 215, 0)) # Auriu


    def draw(self, win):
        if self.image:
            win.blit(self.image, (self.x, self.y))

    def move(self):
        self.x = self.x - self.vel
        self.hitbox = (self.x, self.y, self.width, self.height)
