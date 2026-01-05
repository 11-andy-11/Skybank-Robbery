import pygame
import os

# --- Window Constants ---
WIN_WIDTH = 1024
WIN_HEIGHT = 768
FPS = 30

# --- Path to Assets Directory ---
try:
    BASE_DIR = os.path.dirname(__file__)
    ASSET_DIR = os.path.join(BASE_DIR, 'photos')
except NameError: 
    ASSET_DIR = 'photos' 

# --- Load Images ---
images_loaded = False
try:
    # 1. Image for flying STRAIGHT (Single image, not a list)
    FLY_STRAIGHT_IMG = pygame.image.load(os.path.join(ASSET_DIR, 'forward.png'))
    
    # 2. Vector for flying UP (9 images)
    # I loaded 'up.png' 9 times (or variants). If you have up1.png, up2.png, modify here.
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
    
    # 3. Vector for flying DOWN (9 images)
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

    # --- Load Game Object Images ---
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

    # --- BACKGROUND MUSIC & SOUNDS ---
    pygame.mixer.init() # Initialize the sound system

    try:
        SOUND_DIR = os.path.join(BASE_DIR, 'sounds')
    except NameError:
        SOUND_DIR = 'sounds'

    # Global variables for sounds (initialized to None to avoid crashes if files are missing)
    SHOOT_SOUND = None
    EXPLOSION_SOUND = None
    OUT_OF_AMMO_SOUND = None
    GAME_OVER_SOUND = None

    try:
        SHOOT_SOUND = pygame.mixer.Sound(os.path.join(SOUND_DIR, 'shoot.wav'))
        SHOOT_SOUND.set_volume(0.3) # 30% Volume (so it's not deafening)

        EXPLOSION_SOUND = pygame.mixer.Sound(os.path.join(SOUND_DIR, 'explosion.wav'))
        EXPLOSION_SOUND.set_volume(0.4)

        OUT_OF_AMMO_SOUND = pygame.mixer.Sound(os.path.join(SOUND_DIR, 'out_of_ammo.wav'))
        OUT_OF_AMMO_SOUND.set_volume(0.6) # A bit louder to be heard clearly

        GAME_OVER_SOUND = pygame.mixer.Sound(os.path.join(SOUND_DIR, 'game_over.wav'))
        GAME_OVER_SOUND.set_volume(1.0) # Max volume

        # Load Background Music
        pygame.mixer.music.load(os.path.join(SOUND_DIR, 'music.mp3'))
        pygame.mixer.music.set_volume(0.2) # Lower music volume so effects can be heard

        print("Sounds loaded successfully.")
        
    except Exception as e:
        print(f"Error loading sounds: {e}")
        print("Ensure you have the 'sounds' folder and files like shoot.wav, explosion.wav, music.wav")

    print("Basic assets loaded successfully.")
    
except pygame.error as e:
    print(f"Error loading base images: {e}")
    print("Ensure you have the images in the 'photos/' folder.")