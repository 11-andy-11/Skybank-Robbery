import pygame
import os
from settings import *
from pickup import Pickup

class HealthPack(Pickup):
    def __init__(self, x, y, size_type):
        # 1. Calculăm dimensiunile și valoarea specifică pentru VIAȚĂ
        self.value = 0
        w, h = 30, 30

        if size_type == 'small':
            w, h = 40, 40
            self.value = 10 # 10 HP
        elif size_type == 'medium':
            w, h = 64, 64
            self.value = 25 # 25 HP
        else: # large
            w, h = 90, 90
            self.value = 50 # 50 HP

        # 2. Încărcăm imaginea specifică (health_pack.png)
        img = None
        if 'HEALTH_PACK_IMG' in globals() and HEALTH_PACK_IMG:
             img = pygame.transform.scale(HEALTH_PACK_IMG, (w, h))
        else:
             # Fallback
             try:
                base_img = pygame.image.load(os.path.join(ASSET_DIR, 'health_pack.png'))
                img = pygame.transform.scale(base_img, (w, h))
             except Exception as e:
                print(f"Eroare imagine health: {e}")
                # Dacă nu o găsim, facem un pătrat ROȘU (specific pentru viață)
                img = pygame.Surface((w, h))
                img.fill((255, 0, 0))

        # 3. Apelăm părintele (Pickup)
        super().__init__(x, y, w, h, img)