# coin.py
from pickup import Pickup
import pygame
import os
from settings import *

class Coin(Pickup):
    def __init__(self, x, y, size_type):
        # 1. Calculăm valorile specifice AICI
        self.value = 0
        width = 30
        height = 30
        
        # Logica mutată din vechiul Pickup
        if size_type == 'small':
            width, height = 40, 40
            self.value = 3
        elif size_type == 'medium':
            width, height = 64, 64
            self.value = 5
        else:
            width, height = 90, 90
            self.value = 7

        # Încărcăm imaginea
        img = None
        if 'MONEY_BAG_IMG' in globals() and MONEY_BAG_IMG:
             img = pygame.transform.scale(MONEY_BAG_IMG, (width, height))
        else:
             # Fallback simplificat
             img = pygame.Surface((width, height))
             img.fill((255, 215, 0))

        # 2. Apelăm părintele cu datele gata calculate
        super().__init__(x, y, width, height, img)