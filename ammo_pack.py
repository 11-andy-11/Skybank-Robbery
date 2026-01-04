import pygame
import os
from settings import *
from pickup import Pickup

class AmmoPack(Pickup):
    def __init__(self, x, y, size_type):
        # 1. Calculăm dimensiunile și valoarea specifică pentru MUNIȚIE
        self.value = 0
        w, h = 30, 30

        if size_type == 'small':
            w, h = 40, 40
            self.value = 3  # 3 gloanțe
        elif size_type == 'medium':
            w, h = 64, 64
            self.value = 5  # 5 gloanțe
        else: # large
            w, h = 90, 90
            self.value = 7  # 7 gloanțe

        # 2. Încărcăm imaginea specifică (ammo_bag.png)
        img = None
        # Verificăm dacă imaginea a fost încărcată deja în settings.py
        if 'AMMO_BAG_IMG' in globals() and AMMO_BAG_IMG:
             img = pygame.transform.scale(AMMO_BAG_IMG, (w, h))
        else:
             # Fallback: încercăm să o încărcăm de pe disc
             try:
                base_img = pygame.image.load(os.path.join(ASSET_DIR, 'ammo_bag.png'))
                img = pygame.transform.scale(base_img, (w, h))
             except Exception as e:
                print(f"Eroare imagine ammo: {e}")
                # Dacă nu o găsim, facem un pătrat ALBASTRU (ca să îl deosebim de bani)
                img = pygame.Surface((w, h))
                img.fill((0, 0, 255)) 

        # 3. Apelăm părintele (Pickup) să se ocupe de mișcare și hitbox
        super().__init__(x, y, w, h, img)