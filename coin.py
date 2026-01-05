from pickup import Pickup
import pygame
import os
from settings import *

class Coin(Pickup):
    def __init__(self, x, y, size_type):
        # We calculate the specific values HERE
        self.value = 0
        width = 30
        height = 30
        
        # Logic moved from the old Pickup class
        if size_type == 'small':
            width, height = 40, 40
            self.value = 3
        elif size_type == 'medium':
            width, height = 64, 64
            self.value = 5
        else:
            width, height = 90, 90
            self.value = 7

        # Load the image
        img = None
        if 'MONEY_BAG_IMG' in globals() and MONEY_BAG_IMG:
             img = pygame.transform.scale(MONEY_BAG_IMG, (width, height))
        else:
             # Simplified fallback
             img = pygame.Surface((width, height))
             img.fill((255, 215, 0))

        # 2. Call the parent with the calculated data
        super().__init__(x, y, width, height, img)