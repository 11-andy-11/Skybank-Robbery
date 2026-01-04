import pygame
from settings import * # Constantele și imaginile
from player import Player   # Clasa ta
from bullet import Bullet   # Clasa ta
from bomb import Bomb
from pickup import Pickup
from coin import Coin
from ammo_pack import AmmoPack
from health_pack import HealthPack
from background import Background

import random
from utils import check_collision

def run_game(win, clock):

    pygame.font.init()

    font = pygame.font.SysFont('arial', 30, True)
    game_over_font = pygame.font.SysFont('comicsans', 100, True)
    pause_title_font = pygame.font.SysFont('comicsans', 70, True)
    pause_button_font = pygame.font.SysFont('arial', 35, True)
    warning_font = pygame.font.SysFont('impact', 50) # Font mare și gros

    # --- PORNEȘTE MUZICA ---
    try:
        # -1 înseamnă că se repetă la infinit (loop)
        pygame.mixer.music.play(-1) 
    except Exception:
        pass

    # --- Creare Obiecte ---
    plane = Player(100, WIN_HEIGHT // 2, 64, 64)
    bullets = []
    bombs = []
    pickups = []
    score = 0

    # --- Variabile pentru Dificultate ---
    ADD_BOMB_EVENT = pygame.USEREVENT + 1
    base_spawn_time = 2000
    pygame.time.set_timer(ADD_BOMB_EVENT, base_spawn_time)
    start_ticks = pygame.time.get_ticks()

    # --- Eveniment pentru pickup ---
    ADD_PICKUP_EVENT = pygame.USEREVENT + 2 
    pygame.time.set_timer(ADD_PICKUP_EVENT, 3000)

    # --- BACKGROUND (Parallax) ---
    bg_far = Background(BG_FAR_IMG, speed=1)
    bg_near = Background(BG_NEAR_IMG, speed=3)

    # --- FUNCȚIE PAUSE MENU ---
    def show_pause_menu():
        pygame.mouse.set_visible(True)
        # --- COLORS ---
        WHITE = (255, 255, 255)
        BLACK = (0, 0, 0)
        HOVER_COLOR = (200, 200, 200)
        
        # --- BLUR EFFECT ---
        # Capturăm ecranul curent
        screenshot = win.copy()

        pygame.mixer.music.pause()
        
        # Creăm un overlay semi-transparent
        blur_surface = pygame.Surface((WIN_WIDTH, WIN_HEIGHT))
        blur_surface.set_alpha(180)  # Transparență
        blur_surface.fill((20, 20, 40))  # Albastru închis
        
        # --- BUTTON DIMENSIONS ---
        button_width = 300
        button_height = 60
        button_x = WIN_WIDTH // 2 - button_width // 2
        button_spacing = 80
        
        continue_button = pygame.Rect(button_x, 220, button_width, button_height)
        restart_button = pygame.Rect(button_x, 220 + button_spacing, button_width, button_height)
        menu_button = pygame.Rect(button_x, 220 + button_spacing * 2, button_width, button_height)
        quit_button = pygame.Rect(button_x, 220 + button_spacing * 3, button_width, button_height)
        
        # --- PAUSE LOOP ---
        paused = True
        choice = None
        
        while paused:
            clock.tick(60)
            mouse_pos = pygame.mouse.get_pos()
            
            # --- EVENTS ---
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    choice = "quit"
                    paused = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        choice = "continue"
                        paused = False
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if continue_button.collidepoint(mouse_pos):
                        choice = "continue"
                        paused = False
                    elif restart_button.collidepoint(mouse_pos):
                        choice = "restart"
                        paused = False
                    elif menu_button.collidepoint(mouse_pos):
                        choice = "menu"
                        paused = False
                    elif quit_button.collidepoint(mouse_pos):
                        choice = "quit"
                        paused = False
            
            # --- DRAW ---
            win.blit(screenshot, (0, 0))  # Ecranul original
            win.blit(blur_surface, (0, 0))  # Overlay blur
            
            # Title
            title = pause_title_font.render("PAUSED", True, WHITE)
            title_rect = title.get_rect(center=(WIN_WIDTH // 2, 120))
            win.blit(title, title_rect)
            
            # --- CONTINUE BUTTON ---
            if continue_button.collidepoint(mouse_pos):
                pygame.draw.rect(win, HOVER_COLOR, continue_button, border_radius=10)
            else:
                pygame.draw.rect(win, WHITE, continue_button, border_radius=10)
            pygame.draw.rect(win, BLACK, continue_button, 3, border_radius=10)
            text = pause_button_font.render("CONTINUE", True, BLACK)
            text_rect = text.get_rect(center=continue_button.center)
            win.blit(text, text_rect)
            
            # --- RESTART BUTTON ---
            if restart_button.collidepoint(mouse_pos):
                pygame.draw.rect(win, HOVER_COLOR, restart_button, border_radius=10)
            else:
                pygame.draw.rect(win, WHITE, restart_button, border_radius=10)
            pygame.draw.rect(win, BLACK, restart_button, 3, border_radius=10)
            text = pause_button_font.render("RESTART", True, BLACK)
            text_rect = text.get_rect(center=restart_button.center)
            win.blit(text, text_rect)
            
            # --- MAIN MENU BUTTON ---
            if menu_button.collidepoint(mouse_pos):
                pygame.draw.rect(win, HOVER_COLOR, menu_button, border_radius=10)
            else:
                pygame.draw.rect(win, WHITE, menu_button, border_radius=10)
            pygame.draw.rect(win, BLACK, menu_button, 3, border_radius=10)
            text = pause_button_font.render("MAIN MENU", True, BLACK)
            text_rect = text.get_rect(center=menu_button.center)
            win.blit(text, text_rect)
            
            # --- QUIT BUTTON ---
            if quit_button.collidepoint(mouse_pos):
                pygame.draw.rect(win, HOVER_COLOR, quit_button, border_radius=10)
            else:
                pygame.draw.rect(win, WHITE, quit_button, border_radius=10)
            pygame.draw.rect(win, BLACK, quit_button, 3, border_radius=10)
            text = pause_button_font.render("QUIT", True, BLACK)
            text_rect = text.get_rect(center=quit_button.center)
            win.blit(text, text_rect)
            
            pygame.display.update()

        pygame.mouse.set_visible(False)
        pygame.mixer.music.unpause()
        return choice

    # --- Functii interne ---
    def redrawGameWindow():
        if not game_over:
            bg_far.draw(win)
            bg_near.draw(win)
        
        plane.draw(win)

        for bomb in bombs:
            bomb.draw(win)

        for pickup in pickups:
            pickup.draw(win)
        
        for bullet in bullets:
            bullet.draw(win)

        score_text = font.render(f"Score: {score}", 1, (255, 255, 255))
        win.blit(score_text, (10, 10))

        ammo_text = font.render(f"Ammo: {plane.ammo}", 1, (255, 255, 255))
        win.blit(ammo_text, (10, 40))

        if no_ammo_blink_count > 0 and (no_ammo_blink_count % 2 == 0):
            warn_text = warning_font.render("OUT OF AMMO!", 1, (255, 0, 0)) # Roșu
            text_rect = warn_text.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2 - 50))
            win.blit(warn_text, text_rect)

        if ammo_full_timer > 0:
            # Text Portocaliu (Orange) ca să difere de cel Roșu
            full_text = warning_font.render("AMMO IS FULL!", 1, (255, 165, 0)) 
            text_rect = full_text.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2))
            win.blit(full_text, text_rect)

        if health_full_timer > 0:
            # Text Verde (Green)
            health_text = warning_font.render("FULL HEALTH!", 1, (0, 255, 0)) 
            text_rect = health_text.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2))
            win.blit(health_text, text_rect)

        if game_over:
            text = game_over_font.render("GAME OVER", 1, (255, 0, 0))
            text_rect = text.get_rect(center=(WIN_WIDTH/2, WIN_HEIGHT/2))
            win.blit(text, text_rect)

        pygame.display.update()

    def try_spawn_bomb():
        size_choice = random.choice(['small', 'small', 'medium', 'medium', 'large']) 
        temp_bomb = Bomb(WIN_WIDTH + 50, 0, size_choice) 
        
        for _ in range(5):
            rand_y = random.randrange(50, WIN_HEIGHT - temp_bomb.height - 50)
            new_rect = pygame.Rect(WIN_WIDTH, rand_y, temp_bomb.width, temp_bomb.height)
            
            collision = False
            for b in bombs:
                existing_rect = pygame.Rect(b.x, b.y, b.width, b.height)
                if new_rect.colliderect(existing_rect.inflate(50, 50)):
                    collision = True
                    break
            
            if not collision:
                bombs.append(Bomb(WIN_WIDTH, rand_y, size_choice))
                break

    def try_spawn_pickup():
        size_choice = random.choice(['small', 'small', 'small', 'medium', 'medium', 'large'])
        type_choice = random.choice(['coin', 'coin', 'coin', 'ammo', 'health', 'health'])
        
        # 2. Creăm obiectul specific TEMPORAR (ca să îi știm dimensiunile width/height)
        # Îl punem inițial la Y=0, îl vom muta mai jos când testăm pozițiile
        temp_pickup = None
        spawn_x = WIN_WIDTH + 50

        if type_choice == 'coin':
            temp_pickup = Coin(spawn_x, 0, size_choice)
        elif type_choice == 'ammo':
            # Atenție: Asigură-te că numele clasei e corect (Ammo sau AmmoPack)
            temp_pickup = AmmoPack(spawn_x, 0, size_choice) 
        elif type_choice == 'health':
            temp_pickup = HealthPack(spawn_x, 0, size_choice)
        
        for _ in range(5):
            rand_y = random.randrange(50, WIN_HEIGHT - temp_pickup.height - 50)
            new_rect = pygame.Rect(WIN_WIDTH, rand_y, temp_pickup.width, temp_pickup.height)
            
            collision = False
            
            for b in bombs:
                b_rect = pygame.Rect(b.x, b.y, b.width, b.height)
                if new_rect.colliderect(b_rect.inflate(60, 60)): 
                    collision = True
                    break
            
            if not collision:
                for p in pickups:
                    p_rect = pygame.Rect(p.x, p.y, p.width, p.height)
                    if new_rect.colliderect(p_rect.inflate(50, 50)):
                        collision = True
                        break
            
            if not collision:
                if type_choice == 'coin':
                    pickups.append(Coin(WIN_WIDTH, rand_y, size_choice))
                elif type_choice == 'ammo':
                    pickups.append(AmmoPack(WIN_WIDTH, rand_y, size_choice))
                elif type_choice == 'health':
                    pickups.append(HealthPack(WIN_WIDTH, rand_y, size_choice))
                break

    no_ammo_blink_count = 0  # Câte "stări" mai are de parcurs (aprins/stins)
    no_ammo_timer = 0        # Cronometru pentru durata fiecărei clipiri
    ammo_full_timer = 0
    health_full_timer = 0

    # --- FADE IN FROM BLACK ---
    fade = pygame.Surface((WIN_WIDTH, WIN_HEIGHT))
    fade.fill((0, 0, 0))
    pygame.mouse.set_visible(False)

    for alpha in range(255, -1, -8):
        fade.set_alpha(alpha)
        bg_far.update()
        bg_near.update()
        bg_far.draw(win)
        bg_near.draw(win)
        plane.draw(win)
        win.blit(fade, (0, 0))
        pygame.display.update()
        clock.tick(60)

    # --- Bucla Principală ---
    game_over = False 
    run = True

    while run:
        clock.tick(FPS)

        seconds_played = (pygame.time.get_ticks() - start_ticks) // 1000
        current_spawn_time = max(500, base_spawn_time - (seconds_played * 50))
        
        #bg_near.speed = min(6, 2 + seconds_played * 0.05)
        #bg_far.speed = min(3, 0.5 + seconds_played * 0.02)

        if ammo_full_timer > 0:
            ammo_full_timer = ammo_full_timer - 1

        if health_full_timer > 0:
            health_full_timer = health_full_timer - 1

        # --- LOGICA DE ACTUALIZARE CLIPIRE ---
        if no_ammo_blink_count > 0:
            if no_ammo_timer > 0:
                no_ammo_timer = no_ammo_timer - 1
            else:
                # Când timerul e gata, trecem la următoarea stare (din 6 în 5, din 5 în 4...)
                no_ammo_blink_count = no_ammo_blink_count - 1
                no_ammo_timer = 10 # Resetăm timerul pentru următoarea fază

        bg_far.update()
        bg_near.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            # --- PAUSE CU ESC ---
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE and not game_over:
                    pause_choice = show_pause_menu()
                    
                    if pause_choice == "continue":
                        pass  # Continuă jocul
                    elif pause_choice == "restart":
                        return "restart"  # Returnează signal pentru restart
                    elif pause_choice == "menu":
                        return "menu"  # Returnează signal pentru meniu
                    elif pause_choice == "quit":
                        return "quit"
    
            if event.type == ADD_BOMB_EVENT:
                try_spawn_bomb()
                pygame.time.set_timer(ADD_BOMB_EVENT, int(current_spawn_time))

            if event.type == ADD_PICKUP_EVENT:
                try_spawn_pickup()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if plane.flying_straight and event.button == 1 and not game_over: 
                    if plane.ammo > 0:
                        plane.ammo -= 1

                        # --- SUNET TRAGERE ---
                        if SHOOT_SOUND:
                            SHOOT_SOUND.play()

                        bullet_w = 30
                        bullet_h = 20
                        spawn_x = plane.x + plane.width
                        spawn_y = plane.y + (plane.height // 2) - (bullet_h // 2)
                        bullets.append(Bullet(spawn_x, spawn_y, bullet_w, bullet_h))
                    else:
                        print("Fără muniție!")

                        # --- SUNET EMPTY ---
                        if OUT_OF_AMMO_SOUND:
                            OUT_OF_AMMO_SOUND.play()

                        if no_ammo_blink_count == 0: # Doar dacă nu rulează deja
                            no_ammo_blink_count = 6
                            no_ammo_timer = 10 # Cât de repede clipește (10 frame-uri)

        if not game_over:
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

            for bullet in bullets[:]:
                bullet.move()
                if bullet.x > WIN_WIDTH:
                    bullets.remove(bullet)
                    continue
                    
                for bomb in bombs[:]:
                    bullet_rect = (bullet.x, bullet.y, bullet.width, bullet.height)
                    bomb_rect = (bomb.x, bomb.y, bomb.width, bomb.height)
                    
                    if check_collision(bullet_rect, bomb_rect):
                        destroyed = bomb.hit()
                        bullets.remove(bullet)

                        # --- SUNET EXPLOZIE (Dacă bomba e distrusă sau doar lovită) ---
                        if EXPLOSION_SOUND:
                            EXPLOSION_SOUND.play()
                        
                        if destroyed:
                            bombs.remove(bomb)
                        break

            for bomb in bombs[:]:
                bomb.move()
                if bomb.x + bomb.width < 0:
                    bombs.remove(bomb)
                    continue
                    
                plane_rect = (plane.x, plane.y, plane.width, plane.height)
                bomb_rect = (bomb.x, bomb.y, bomb.width, bomb.height)
                
                if check_collision(plane_rect, bomb_rect):
                    plane.take_damage(bomb.damage)
                    bombs.remove(bomb)

                    # --- SUNET EXPLOZIE (Dacă bomba e distrusă sau doar lovită) ---
                    if EXPLOSION_SOUND:
                        EXPLOSION_SOUND.play()
                    
                    if plane.health <= 0:
                        # 1. Oprim muzica de fundal ca să se audă sunetul de final
                        pygame.mixer.music.stop()
                        
                        # 2. Pornim sunetul de Game Over
                        if GAME_OVER_SOUND:
                            GAME_OVER_SOUND.play()
                            
                        # -----------------------------
                        game_over = True
                        print("Jocul s-a terminat!")

            for pickup in pickups[:]:
                pickup.move()
                
                if pickup.x + pickup.width < 0:
                    pickups.remove(pickup)
                    continue
                
                plane_rect = (plane.x, plane.y, plane.width, plane.height)
                pickup_rect = (pickup.x, pickup.y, pickup.width, pickup.height)
                
                if check_collision(plane_rect, pickup_rect):
                    if isinstance(pickup, Coin):
                        score = score + pickup.value
                        pickups.remove(pickup)

                    elif isinstance(pickup, AmmoPack):
                        added = plane.add_ammo(pickup.value)

                        if added:
                            pickups.remove(pickup)
                        else:
                            print("Ammo Full!")
                            ammo_full_timer = 90
                            pickups.remove(pickup)
    
                    elif isinstance(pickup, HealthPack):
                        added = plane.add_health(pickup.value)
                        
                        if added:
                            pickups.remove(pickup)
                        else:
                            print("Health Full!")
                            health_full_timer = 90 # 3 secunde
                            pickups.remove(pickup) # Ștergem pachetul oricum

        redrawGameWindow()