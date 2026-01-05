import pygame
import os
from settings import *
from pickup import Pickup

class AmmoPack(Pickup):
    def __init__(self, x, y, size_type):
        # Calculate specific dimensions and value for AMMO
        self.value = 0
        w, h = 30, 30

        if size_type == 'small':
            w, h = 40, 40
            self.value = 3  # 3 bullets
        elif size_type == 'medium':
            w, h = 64, 64
            self.value = 5  # 5 bullets
        else: # large
            w, h = 90, 90
            self.value = 7  # 7 bullets

        # Load the specific image (ammo_bag.png)
        img = None
        # Check if the image was already loaded in settings.py
        if 'AMMO_BAG_IMG' in globals() and AMMO_BAG_IMG:
             img = pygame.transform.scale(AMMO_BAG_IMG, (w, h))
        else:
             # Fallback: try to load it from the disk
             try:
                base_img = pygame.image.load(os.path.join(ASSET_DIR, 'ammo_bag.png'))
                img = pygame.transform.scale(base_img, (w, h))
             except Exception as e:
                print(f"Ammo image error: {e}")
                # If not found, create a BLUE square (to distinguish it from money)
                img = pygame.Surface((w, h))
                img.fill((0, 0, 255)) 

        # 3. Call the parent (Pickup) to handle movement and hitbox
        super().__init__(x, y, w, h, img)