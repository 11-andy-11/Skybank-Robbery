import pygame
import os
from settings import *

def play_intro(win, clock):
    pygame.mouse.set_visible(False)
    # ---------- LOAD ASSETS ----------
    bg = pygame.image.load(os.path.join("photos", "bg_far.png")).convert()
    bg = pygame.transform.scale(bg, (WIN_WIDTH, WIN_HEIGHT))

    plane_img = pygame.image.load(os.path.join("photos", "forward.png")).convert_alpha()
    plane_img = pygame.transform.scale(plane_img, (170, 170))

    plane_x = -150
    plane_y = WIN_HEIGHT // 2 - 64
    
    fade = pygame.Surface((WIN_WIDTH, WIN_HEIGHT))
    fade.fill((0, 0, 0))

    # ---------- FADE IN ----------
    for alpha in range(255, -1, -8):
        clock.tick(60)
        win.blit(bg, (0, 0))
        win.blit(plane_img, (plane_x, plane_y))
        fade.set_alpha(alpha)
        win.blit(fade, (0, 0))
        pygame.display.update()

    # ---------- ENTER ----------
    target_x = WIN_WIDTH // 2 - 64
    while plane_x < target_x:
        clock.tick(60)
        plane_x += 5
        win.blit(bg, (0, 0))
        win.blit(plane_img, (plane_x, plane_y))
        pygame.display.update()

    # ---------- PAUSE ----------
    pause_start = pygame.time.get_ticks()
    while pygame.time.get_ticks() - pause_start < 1000:
        clock.tick(60)
        win.blit(bg, (0, 0))
        win.blit(plane_img, (plane_x, plane_y))
        pygame.display.update()

    # ---------- TAKEOFF ----------
    speed = 5
    while plane_x < WIN_WIDTH + 200:
        clock.tick(60)
        speed += 0.3
        plane_x += speed
        plane_y -= 0.15
        win.blit(bg, (0, 0))
        win.blit(plane_img, (plane_x, plane_y))
        pygame.display.update()

    # ---------- FADE OUT ----------
    for alpha in range(0, 256, 10):
        clock.tick(60)
        win.blit(bg, (0, 0))
        win.blit(plane_img, (plane_x, plane_y))
        fade.set_alpha(alpha)
        win.blit(fade, (0, 0))
        pygame.display.update()
