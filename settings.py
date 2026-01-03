# settings.py
import pygame
import os

# --- Constante Fereastră ---
WIN_WIDTH = 1024
WIN_HEIGHT = 768
FPS = 30

# --- Calea către folderul de resurse ---
try:
    BASE_DIR = os.path.dirname(__file__)
    ASSET_DIR = os.path.join(BASE_DIR, 'photos')
except NameError: 
    ASSET_DIR = 'photos' 


# --- Încărcare Imagini ---
images_loaded = False
try:
    # 1. Imaginea pentru mers DREPT (Singulară, nu listă)
    FLY_STRAIGHT_IMG = pygame.image.load(os.path.join(ASSET_DIR, 'forward.png'))
    
    # 2. Vector pentru mers în SUS (9 imagini)
    # Am încărcat 'up.png' de 9 ori. Dacă ai up1.png, up2.png, modifică aici.
    FLY_UP_IMGS = [
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png'))
    ]
    
    # 3. Vector pentru mers în JOS (9 imagini)
    FLY_DOWN_IMGS = [
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png'))
    ]

    # --- Imagine Glonț ---
    BULLET_IMG = pygame.image.load(os.path.join(ASSET_DIR, 'bullet.png'))
    BOMB_IMG = pygame.image.load(os.path.join(ASSET_DIR, 'bomb.png'))
    MONEY_BAG_IMG = pygame.image.load(os.path.join(ASSET_DIR, 'money_bag.png'))
    AMMO_BAG_IMG = pygame.image.load(os.path.join(ASSET_DIR, 'ammo_bag.png'))
    HEALTH_PACK_IMG = pygame.image.load(os.path.join(ASSET_DIR, 'health_pack.png'))
    BG_FAR_IMG = pygame.image.load(os.path.join(ASSET_DIR, "bg_far.png"))
    BG_NEAR_IMG = pygame.image.load(os.path.join(ASSET_DIR, "bg_near.png"))

    # Scale to screen size
    BG_FAR_IMG = pygame.transform.scale(BG_FAR_IMG, (WIN_WIDTH, WIN_HEIGHT))
    BG_NEAR_IMG = pygame.transform.scale(BG_NEAR_IMG, (WIN_WIDTH, WIN_HEIGHT))

    images_loaded = True
    print("Resursele de bază au fost încărcate corect.")
    
except pygame.error as e:
    print(f"Eroare la încărcarea imaginilor de bază: {e}")
    print("Asigură-te că ai imaginile în folderul 'photos/'.")