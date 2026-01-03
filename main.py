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

def run_game(win, clock):
    pygame.font.init()

    
    font = pygame.font.SysFont('arial', 30, True)
    game_over_font = pygame.font.SysFont('comicsans', 100, True)
    pause_title_font = pygame.font.SysFont('comicsans', 70, True)
    pause_button_font = pygame.font.SysFont('arial', 35, True)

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

        score_text = font.render(f"Score: {score}", 1, (0, 0, 0))
        win.blit(score_text, (10, 10))

        ammo_text = font.render(f"Ammo: {plane.ammo}", 1, (0, 0, 0))
        win.blit(ammo_text, (10, 40))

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
        type_choice = random.choice(['coin', 'coin', 'coin', 'ammo', 'health'])
        temp_pickup = Pickup(WIN_WIDTH + 50, 0, type_choice, size_choice)
        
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
                if type_choice == 'health':
                    pickups.append(HealthPack(WIN_WIDTH, rand_y, size_choice))
                else:
                    pickups.append(Pickup(WIN_WIDTH, rand_y, type_choice, size_choice))
                break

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
        
        bg_near.speed = min(6, 2 + seconds_played * 0.05)
        bg_far.speed = min(3, 0.5 + seconds_played * 0.02)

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
                        bullet_w = 30
                        bullet_h = 20
                        spawn_x = plane.x + plane.width
                        spawn_y = plane.y + (plane.height // 2) - (bullet_h // 2)
                        bullets.append(Bullet(spawn_x, spawn_y, bullet_w, bullet_h))
                    else:
                        print("Fără muniție!")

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
                    
                    if plane.health <= 0:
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
                    if pickup.type == 'coin':
                        score = score + pickup.value
                    elif pickup.type == 'ammo':
                        plane.add_ammo(pickup.value)
                    elif pickup.type == 'health':
                        plane.add_health(pickup.value)
                    pickups.remove(pickup)

        redrawGameWindow()
