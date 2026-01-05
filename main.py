import pygame
from settings import * 
from player import Player   
from bullet import Bullet   
from bomb import Bomb
from pickup import Pickup
from coin import Coin
from ammo_pack import AmmoPack
from health_pack import HealthPack
from background import Background
from pause_menu import show_pause_menu  
from spawn_functions import *

import random
from utils import check_collision

def run_game(win, clock):
    pygame.font.init()

    font = pygame.font.SysFont('arial', 30, True)
    game_over_font = pygame.font.SysFont('comicsans', 100, True)
    pause_title_font = pygame.font.SysFont('comicsans', 70, True)
    pause_button_font = pygame.font.SysFont('arial', 35, True)
    warning_font = pygame.font.SysFont('impact', 50) # Large and bold font

    try:
        # -1 means it repeats infinitely (loop)
        pygame.mixer.music.play(-1) 
    except Exception:
        pass

    # --- Create Objects ---
    plane = Player(100, WIN_HEIGHT // 2, 64, 64)
    bullets = []
    bombs = []
    pickups = []
    score = 0

    # Difficulty Variables 
    ADD_BOMB_EVENT = pygame.USEREVENT + 1
    base_spawn_time = 2000
    pygame.time.set_timer(ADD_BOMB_EVENT, base_spawn_time)
    start_ticks = pygame.time.get_ticks()

    # Pickup Event 
    ADD_PICKUP_EVENT = pygame.USEREVENT + 2 
    pygame.time.set_timer(ADD_PICKUP_EVENT, 3000)

    # BACKGROUND (Parallax) 
    bg_far = Background(BG_FAR_IMG, speed=1)
    bg_near = Background(BG_NEAR_IMG, speed=3)

    # Internal drawing function 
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
            warn_text = warning_font.render("OUT OF AMMO!", 1, (255, 0, 0)) # Red
            text_rect = warn_text.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2 - 50))
            win.blit(warn_text, text_rect)

        if ammo_full_timer > 0:
            # Orange text to differentiate from Red
            full_text = warning_font.render("AMMO IS FULL!", 1, (255, 165, 0)) 
            text_rect = full_text.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2))
            win.blit(full_text, text_rect)

        if health_full_timer > 0:
            # Green text
            health_text = warning_font.render("FULL HEALTH!", 1, (0, 255, 0)) 
            text_rect = health_text.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2))
            win.blit(health_text, text_rect)

        if game_over:
            text = game_over_font.render("GAME OVER", 1, (255, 0, 0))
            text_rect = text.get_rect(center=(WIN_WIDTH/2, WIN_HEIGHT/2))
            win.blit(text, text_rect)

        pygame.display.update()

    no_ammo_blink_count = 0  # How many "states" left to cycle (on/off)
    no_ammo_timer = 0        # Timer for the duration of each blink
    ammo_full_timer = 0
    health_full_timer = 0

    # FADE IN FROM BLACK 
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

    # Main Loop 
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

        # BLINK UPDATE LOGIC 
        if no_ammo_blink_count > 0:
            if no_ammo_timer > 0:
                no_ammo_timer = no_ammo_timer - 1
            else:
                # When timer finishes, go to next state (from 6 to 5, 5 to 4...)
                no_ammo_blink_count = no_ammo_blink_count - 1
                no_ammo_timer = 10 # Reset timer for next phase

        bg_far.update()
        bg_near.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            # --- PAUSE WITH ESC ---
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE and not game_over:
                    pause_choice = show_pause_menu(win, clock)
                    
                    if pause_choice == "continue":
                        pass  # Continue game
                    elif pause_choice == "restart":
                        return "restart"  # Return signal for restart
                    elif pause_choice == "menu":
                        return "menu"  # Return signal for menu
                    elif pause_choice == "quit":
                        return "quit"
    
            if event.type == ADD_BOMB_EVENT:
                try_spawn_bomb(bombs)
                pygame.time.set_timer(ADD_BOMB_EVENT, int(current_spawn_time))

            if event.type == ADD_PICKUP_EVENT:
                try_spawn_pickup(pickups,bombs)

            if event.type == pygame.MOUSEBUTTONDOWN:
                if plane.flying_straight and event.button == 1 and not game_over: 
                    if plane.ammo > 0:
                        plane.ammo -= 1

                        # SHOOTING SOUND 
                        if SHOOT_SOUND:
                            SHOOT_SOUND.play()

                        bullet_w = 30
                        bullet_h = 20
                        spawn_x = plane.x + plane.width
                        spawn_y = plane.y + (plane.height // 2) - (bullet_h // 2)
                        bullets.append(Bullet(spawn_x, spawn_y, bullet_w, bullet_h))
                    else:
                        print("Out of ammo!")

                        # EMPTY SOUND 
                        if OUT_OF_AMMO_SOUND:
                            OUT_OF_AMMO_SOUND.play()

                        if no_ammo_blink_count == 0: # Only if not already running
                            no_ammo_blink_count = 6
                            no_ammo_timer = 10 # How fast it blinks (10 frames)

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

                        # EXPLOSION SOUND (If bomb destroyed or just hit) 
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

                    # EXPLOSION SOUND (If bomb destroyed or just hit)
                    if EXPLOSION_SOUND:
                        EXPLOSION_SOUND.play()
                    
                    if plane.health <= 0:
                        # 1. Stop background music to hear end sound
                        pygame.mixer.music.stop()
                        
                        # 2. Play Game Over sound
                        if GAME_OVER_SOUND:
                            GAME_OVER_SOUND.play()
                
                        game_over = True
                        print("Game Over!")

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
                            health_full_timer = 90 # 3 seconds
                            pickups.remove(pickup) # Delete pack anyway

        redrawGameWindow()