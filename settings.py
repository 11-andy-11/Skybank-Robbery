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
        pygame.image.load(os.path.join(ASSET_DIR, 'up-30-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up-30-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up-30-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up-30-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up-30-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up-30-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'up.png')),
    ]
    
    # 3. Vector pentru mers în JOS (9 imagini)
    FLY_DOWN_IMGS = [
        pygame.image.load(os.path.join(ASSET_DIR, 'down-15-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down-15-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down-15-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down-30-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down-30-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down-30-degrees.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
        pygame.image.load(os.path.join(ASSET_DIR, 'down.png')),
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

    # --- MUZICĂ DE FUNDAL ---
    pygame.mixer.init() # Inițializăm sistemul de sunet

    try:
        SOUND_DIR = os.path.join(BASE_DIR, 'sounds')
    except NameError:
        SOUND_DIR = 'sounds'

    # Variabile globale pentru sunete (le inițializăm cu None ca să nu crape dacă lipsesc fișierele)
    SHOOT_SOUND = None
    EXPLOSION_SOUND = None
    OUT_OF_AMMO_SOUND = None
    GAME_OVER_SOUND = None

    try:
        SHOOT_SOUND = pygame.mixer.Sound(os.path.join(SOUND_DIR, 'shoot.wav'))
        SHOOT_SOUND.set_volume(0.3) # Volum 30% (să nu fie asurzitor)

        EXPLOSION_SOUND = pygame.mixer.Sound(os.path.join(SOUND_DIR, 'explosion.wav'))
        EXPLOSION_SOUND.set_volume(0.4)

        OUT_OF_AMMO_SOUND = pygame.mixer.Sound(os.path.join(SOUND_DIR, 'out_of_ammo.wav'))
        OUT_OF_AMMO_SOUND.set_volume(0.6) # Un pic mai tare să se audă clar

        GAME_OVER_SOUND = pygame.mixer.Sound(os.path.join(SOUND_DIR, 'game_over.wav'))
        GAME_OVER_SOUND.set_volume(1.0) # Maxim

        # Încărcare muzică de fundal
        pygame.mixer.music.load(os.path.join(SOUND_DIR, 'music.mp3'))
        pygame.mixer.music.set_volume(0.2) # Muzica mai încet, să se audă efectele

        print("Sunetele au fost încărcate corect.")
    except Exception as e:
        print(f"Eroare la încărcarea sunetelor: {e}")
        print("Asigură-te că ai folderul 'sounds' și fișierele shoot.wav, explosion.wav, music.wav")

    print("Resursele de bază au fost încărcate corect.")
    
except pygame.error as e:
    print(f"Eroare la încărcarea imaginilor de bază: {e}")
    print("Asigură-te că ai imaginile în folderul 'photos/'.")