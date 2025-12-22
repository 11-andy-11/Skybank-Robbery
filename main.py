# main.py
import pygame
from settings import * # Constantele și imaginile
from player import Player   # Clasa ta
from bullet import Bullet   # Clasa ta

# --- Importuri pentru colege (vor fi activate de ele) ---
# ...

# --- Inițializare ---
pygame.init()
pygame.font.init() 
win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
pygame.display.set_caption("Pink Sky Scavenger - Core Logic Branch")
clock = pygame.time.Clock()
font = pygame.font.SysFont('comicsans', 30, True) 

# --- Creare Obiecte ---
# MODIFICAT: Am pus 32x32 ca să fie mic, cum ai vrut.
# Poziția de start (100, ...) e mai bună decât 512, ca să înceapă din stânga.
plane = Player(100, WIN_HEIGHT // 2, 64, 64)
bullets = []
bombs = []
pickups = []

# --- Schelet Funcție de Desenare ---
def redrawGameWindow():
    win.fill((0, 0, 0)) # Fundal negru
    
    plane.draw(win) 
    
    for bullet in bullets:
        bullet.draw(win)
        
    pygame.display.update()


# --- Bucla Principală ---
game_over = False 
run = True

while run:
    clock.tick(FPS)
    
    # --- Gestionare Evenimente (Input) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if plane.flying_straight:
                if event.button == 1 and not game_over: 
                    if plane.ammo > 0:
                        plane.ammo -= 1
                        
                        # --- CONFIGURARE GLONȚ ---
                        bullet_w = 30 # Lățime mică
                        bullet_h = 20   # Înălțime mică
                        
                        # FORMULA DE CENTRARE:
                        # X = Capătul din dreapta al avionului (plane.x + plane.width)
                        # Y = Mijlocul avionului (plane.y + plane.height // 2) MINUS jumătate din înălțimea glonțului
                        
                        spawn_x = plane.x + plane.width
                        spawn_y = plane.y + (plane.height // 2) - (bullet_h // 2)
                        
                        bullets.append(Bullet(spawn_x, spawn_y, bullet_w, bullet_h))
                    else:
                        print("Fără muniție!")

    # --- Mișcare Jucător (Logică bazată pe STARE) ---
    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP] and plane.y > plane.vel:
        plane.y -= plane.vel
        plane.up = True
        plane.down = False
        plane.flying_straight = False
    
    elif keys[pygame.K_DOWN] and plane.y < WIN_HEIGHT - plane.height - plane.vel:
        plane.y += plane.vel
        plane.up = False
        plane.down = True
        plane.flying_straight = False
    
    else:
        plane.flying_straight = True
        plane.up = False
        plane.down = False

    # --- Actualizare Gloanțe ---
    for bullet in bullets[:]:
        bullet.move() 
        if bullet.x > WIN_WIDTH:
            bullets.remove(bullet)
            
    # --- Redesenare Fereastră ---
    redrawGameWindow()

pygame.quit()