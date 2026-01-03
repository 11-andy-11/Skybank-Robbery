import pygame
import os
from settings import *
from intro import play_intro
from main import run_game

# --- INIȚIALIZARE PYGAME ---
pygame.init()
win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
pygame.display.set_caption("Skybank Robbery")
clock = pygame.time.Clock()

# --- FUNCȚIE PENTRU MENIU ---
def show_main_menu():
    # --- ARATĂ CURSORUL ---
    pygame.mouse.set_visible(True)
    
    # --- LOAD ASSETS ---
    bg = pygame.image.load(os.path.join("photos", "bg_far.png")).convert()
    bg = pygame.transform.scale(bg, (WIN_WIDTH, WIN_HEIGHT))
    
    # --- FONTS ---
    title_font = pygame.font.SysFont('comicsans', 80, True)
    button_font = pygame.font.SysFont('arial', 40, True)
    
    # --- COLORS ---
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    HOVER_COLOR = (200, 200, 200)
    
    # --- BUTTON DIMENSIONS ---
    button_width = 250
    button_height = 70
    button_x = WIN_WIDTH // 2 - button_width // 2
    
    start_button_y = WIN_HEIGHT // 2 - 50
    quit_button_y = WIN_HEIGHT // 2 + 80
    
    start_button = pygame.Rect(button_x, start_button_y, button_width, button_height)
    quit_button = pygame.Rect(button_x, quit_button_y, button_width, button_height)
    
    # --- FADE IN ---
    fade = pygame.Surface((WIN_WIDTH, WIN_HEIGHT))
    fade.fill((0, 0, 0))
    
    for alpha in range(255, -1, -8):
        clock.tick(60)
        win.blit(bg, (0, 0))
        
        # Title
        title = title_font.render("Skybank Robbery", True, WHITE)
        title_rect = title.get_rect(center=(WIN_WIDTH // 2, 150))
        win.blit(title, title_rect)
        
        fade.set_alpha(alpha)
        win.blit(fade, (0, 0))
        pygame.display.update()
    
    # --- MENU LOOP ---
    running = True
    choice = None
    
    while running:
        clock.tick(60)
        mouse_pos = pygame.mouse.get_pos()
        
        # --- EVENTS ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                choice = "quit"
                running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_button.collidepoint(mouse_pos):
                    choice = "start"
                    running = False
                elif quit_button.collidepoint(mouse_pos):
                    choice = "quit"
                    running = False
        
        # --- DRAW BACKGROUND ---
        win.blit(bg, (0, 0))
        
        # --- DRAW TITLE ---
        title = title_font.render("Skybank Robbery", True, WHITE)
        title_rect = title.get_rect(center=(WIN_WIDTH // 2, 150))
        win.blit(title, title_rect)
        
        # --- DRAW START BUTTON ---
        if start_button.collidepoint(mouse_pos):
            pygame.draw.rect(win, HOVER_COLOR, start_button, border_radius=10)
        else:
            pygame.draw.rect(win, WHITE, start_button, border_radius=10)
        
        pygame.draw.rect(win, BLACK, start_button, 3, border_radius=10)
        start_text = button_font.render("START", True, BLACK)
        start_text_rect = start_text.get_rect(center=start_button.center)
        win.blit(start_text, start_text_rect)
        
        # --- DRAW QUIT BUTTON ---
        if quit_button.collidepoint(mouse_pos):
            pygame.draw.rect(win, HOVER_COLOR, quit_button, border_radius=10)
        else:
            pygame.draw.rect(win, WHITE, quit_button, border_radius=10)
        
        pygame.draw.rect(win, BLACK, quit_button, 3, border_radius=10)
        quit_text = button_font.render("QUIT", True, BLACK)
        quit_text_rect = quit_text.get_rect(center=quit_button.center)
        win.blit(quit_text, quit_text_rect)
        
        pygame.display.update()
    
    return choice

# ========== GAME LOOP ==========
game_running = True

while game_running:
    choice = show_main_menu()
    
    if choice == "start":
        play_intro(win, clock)
        result = run_game(win, clock)
        
        # Loop pentru restart
        while result == "restart":
            play_intro(win, clock)
            result = run_game(win, clock)
        
        # Verificăm rezultatul final
        if result == "quit":
            game_running = False
        # Dacă e "menu", loop-ul exterior va arăta meniul din nou
    
    elif choice == "quit":
        game_running = False

pygame.quit()