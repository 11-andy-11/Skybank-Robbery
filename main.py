# main.py
import pygame
from settings import * # Constantele și imaginile
from player import Player   # Clasa ta
from bullet import Bullet   # Clasa ta
from bomb import Bomb
from pickup import Pickup
from health_pack import HealthPack
from background import Background

import random
from utils import check_collision

# --- Importuri pentru colege (vor fi activate de ele) ---
# ...

# --- Inițializare ---
pygame.init()
pygame.font.init()
win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
pygame.display.set_caption("Pink Sky Scavenger - Core Logic Branch")
clock = pygame.time.Clock()
font = pygame.font.SysFont('arial', 30, True)
game_over_font = pygame.font.SysFont('comicsans', 100, True)

# --- Creare Obiecte ---
# MODIFICAT: Am pus 32x32 ca să fie mic, cum ai vrut.
# Poziția de start (100, ...) e mai bună decât 512, ca să înceapă din stânga.
plane = Player(100, WIN_HEIGHT // 2, 64, 64)
bullets = []
bombs = []
pickups = []
score = 0       # <--- Variabila pentru SCOR

# --- Variabile pentru Dificultate ---
ADD_BOMB_EVENT = pygame.USEREVENT + 1
base_spawn_time = 2000  # 2 secunde initial
pygame.time.set_timer(ADD_BOMB_EVENT, base_spawn_time)
start_ticks = pygame.time.get_ticks() # Pentru a masura timpul scurs

# --- Eveniment pentru pickup ---
ADD_PICKUP_EVENT = pygame.USEREVENT + 2 
pygame.time.set_timer(ADD_PICKUP_EVENT, 3000) # Apar la fiecare 3 secunde

# --- BACKGROUND (Parallax) ---
bg_far = Background(BG_FAR_IMG, speed=1)    # fundal îndepărtat
bg_near = Background(BG_NEAR_IMG, speed=3)  # fundal apropiat

# --- Schelet Funcție de Desenare ---
def redrawGameWindow():
    if not game_over:
        bg_far.draw(win)
        bg_near.draw(win)
    
    plane.draw(win)

    for bomb in bombs:
        bomb.draw(win)

    # --- Desenează Pickups ---
    for pickup in pickups:
        pickup.draw(win)
    
    for bullet in bullets:
        bullet.draw(win)

    # --- AFIȘARE SCOR PE ECRAN ---
    score_text = font.render(f"Score: {score}", 1, (0, 0, 0))
    win.blit(score_text, (10, 10)) # Sus în stânga

    # --- AFIȘARE AMMO PE ECRAN ---
    score_text = font.render(f"Ammo: {plane.ammo}", 1, (0, 0, 0))
    win.blit(score_text, (10, 40)) # Sus în stânga, sub Score

    # --- AFISARE GAME OVER ---
    if game_over:
        text = game_over_font.render("GAME OVER", 1, (255, 0, 0)) # Rosu
        text_rect = text.get_rect(center=(WIN_WIDTH/2, WIN_HEIGHT/2))
        win.blit(text, text_rect)

    pygame.display.update()

# --- Functie pentru a ne asigura ca bombele nu se suprapun ---
def try_spawn_bomb():
    # Alegem aleatoriu tipul
    size_choice = random.choice(['small', 'small', 'medium', 'medium', 'large']) 
    
    # Cream o instanta temporara pentru a verifica dimensiunile
    temp_bomb = Bomb(WIN_WIDTH + 50, 0, size_choice) 
    
    # Incercam sa gasim o pozitie Y libera (incearca de 5 ori)
    for _ in range(5):
        rand_y = random.randrange(50, WIN_HEIGHT - temp_bomb.height - 50)
        new_rect = pygame.Rect(WIN_WIDTH, rand_y, temp_bomb.width, temp_bomb.height)
        
        collision = False
        for b in bombs:
            # Verificăm distanta fata de alte bombe (sa nu fie prea apropiate)
            existing_rect = pygame.Rect(b.x, b.y, b.width, b.height)
            if new_rect.colliderect(existing_rect.inflate(50, 50)):
                collision = True
                break
        
        if collision == False:
            # Cream bomba 'reala' unde s-a gasit loc
            bombs.append(Bomb(WIN_WIDTH, rand_y, size_choice))
            break

def try_spawn_pickup():
    # Alegem mărimea aleatoriu
    size_choice = random.choice(['small', 'small', 'small', 'medium', 'medium', 'large'])

    # ALEGEM TIPUL
    type_choice = random.choice(['coin', 'coin', 'coin', 'ammo', 'health'])
    
    # Creăm unul temporar pentru a ști dimensiunile
    temp_pickup = Pickup(WIN_WIDTH + 50, 0, type_choice, size_choice)
    
    for _ in range(5):
        rand_y = random.randrange(50, WIN_HEIGHT - temp_pickup.height - 50)
        new_rect = pygame.Rect(WIN_WIDTH, rand_y, temp_pickup.width, temp_pickup.height)
        
        collision = False
        
        # 1. Verificăm coliziunea cu BOMBELE existente (Safe Spawn)
        for b in bombs:
            b_rect = pygame.Rect(b.x, b.y, b.width, b.height)
            # Folosim inflate pentru a lăsa un spațiu de siguranță în jur
            if new_rect.colliderect(b_rect.inflate(60, 60)): 
                collision = True
                break
        
        # 2. Verificăm coliziunea cu alte PICKUPS (să nu fie una peste alta)
        if not collision:
            for p in pickups:
                p_rect = pygame.Rect(p.x, p.y, p.width, p.height)
                if new_rect.colliderect(p_rect.inflate(50, 50)):
                    collision = True
                    break
        
        if not collision:
            if type_choice == 'health':
                pickups.append(HealthPack(WIN_WIDTH, rand_y, size_choice))
            else:
                pickups.append(Pickup(WIN_WIDTH, rand_y, type_choice, size_choice))
            break

# --- Bucla Principală ---
game_over = False 
run = True

while run:
    clock.tick(FPS)

    # --- Dificultate Progresiva ---
    # La fiecare 10 secunde, scadem timpul de spawn cu 100ms (pana la minim 500ms)
    seconds_played = (pygame.time.get_ticks() - start_ticks) // 1000
    current_spawn_time = max(500, base_spawn_time - (seconds_played * 50))
    
    # --- Parallax speed scaling ---
    bg_near.speed = min(6, 2 + seconds_played * 0.05)
    bg_far.speed = min(3, 0.5 + seconds_played * 0.02)


    # --- UPDATE BACKGROUND ---
    bg_far.update()
    bg_near.update()

    # --- Gestionare Evenimente (Input) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        
        # Spawn Bombe
        if event.type == ADD_BOMB_EVENT:
            try_spawn_bomb()
            # Resetsm timerul cu noua dificultate
            pygame.time.set_timer(ADD_BOMB_EVENT, int(current_spawn_time))

        if event.type == ADD_PICKUP_EVENT:
            try_spawn_pickup()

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

    if not game_over:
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

    # --- Actualizare Gloante si Coliziuni cu Bombe ---
        for bullet in bullets[:]:
            bullet.move()
            if bullet.x > WIN_WIDTH:
                bullets.remove(bullet)
                continue
                
            # Verificare coliziune Glont -> Bomba
            for bomb in bombs[:]:
                bullet_rect = (bullet.x, bullet.y, bullet.width, bullet.height)
                bomb_rect = (bomb.x, bomb.y, bomb.width, bomb.height)
                
                if check_collision(bullet_rect, bomb_rect):
                    # Glontul a lovit bomba
                    destroyed = bomb.hit()
                    bullets.remove(bullet)
                    
                    if destroyed:
                        bombs.remove(bomb)
                    break # Un glont loveste o singurs bomba

        # --- Actualizare Bombe și Coliziuni cu Jucator ---
        for bomb in bombs[:]:
            bomb.move()
            if bomb.x + bomb.width < 0:
                bombs.remove(bomb)
                continue
                
            # Verificare coliziune Jucator -> Bomba
            plane_rect = (plane.x, plane.y, plane.width, plane.height)
            bomb_rect = (bomb.x, bomb.y, bomb.width, bomb.height)
            
            if check_collision(plane_rect, bomb_rect):
                plane.take_damage(bomb.damage)
                bombs.remove(bomb)
                
                # Verificam daca a murit
                if plane.health <= 0:
                    game_over = True
                    print("Jocul s-a terminat!")

        # --- UPDATE PICKUPS ---
        for pickup in pickups[:]:
            pickup.move()
            
            # Șterge dacă iese din ecran
            if pickup.x + pickup.width < 0:
                pickups.remove(pickup)
                continue
            
            # Verifică coliziunea cu AVIONUL
            plane_rect = (plane.x, plane.y, plane.width, plane.height)
            pickup_rect = (pickup.x, pickup.y, pickup.width, pickup.height)
            
            if check_collision(plane_rect, pickup_rect):
                if pickup.type == 'coin':
                    score = score + pickup.value
                elif pickup.type == 'ammo':
                    plane.add_ammo(pickup.value)
                elif pickup.type == 'health':
                    plane.add_health(pickup.value)
                pickups.remove(pickup)

    # --- Redesenare Fereastră ---
    redrawGameWindow()

pygame.quit()
