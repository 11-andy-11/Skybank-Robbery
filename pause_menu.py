import pygame
from settings import WIN_WIDTH, WIN_HEIGHT

# Initialize fonts here, only once
pygame.font.init()
pause_title_font = pygame.font.SysFont('comicsans', 70, True)
pause_button_font = pygame.font.SysFont('arial', 35, True)

def show_pause_menu(win, clock):
    # Handle MOUSE and AUDIO
    pygame.event.set_grab(False)   # Release the mouse
    pygame.mouse.set_visible(True) # Make it visible
    pygame.mixer.music.pause()     # Pause the music
    
    # Color constants
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    HOVER_COLOR = (200, 200, 200)

    # Visual Setup 
    screenshot = win.copy() # Capture the current game screen
    blur_surface = pygame.Surface((WIN_WIDTH, WIN_HEIGHT))
    blur_surface.set_alpha(180) # Semi-transparent
    blur_surface.fill((20, 20, 40)) # Dark blue-ish tint
    
    # Button dimensions and positions
    button_width = 300
    button_height = 60
    button_x = WIN_WIDTH // 2 - button_width // 2
    button_spacing = 80
    
    continue_button = pygame.Rect(button_x, 220, button_width, button_height)
    restart_button = pygame.Rect(button_x, 220 + button_spacing, button_width, button_height)
    menu_button = pygame.Rect(button_x, 220 + button_spacing * 2, button_width, button_height)
    quit_button = pygame.Rect(button_x, 220 + button_spacing * 3, button_width, button_height)
    
    paused = True
    choice = "continue" 
    
    while paused:
        clock.tick(60) # Menu runs at a constant 60 FPS
        mouse_pos = pygame.mouse.get_pos()
        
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

        # Draw
        win.blit(screenshot, (0, 0))
        win.blit(blur_surface, (0, 0))
        
        title = pause_title_font.render("PAUSED", True, WHITE)
        win.blit(title, title.get_rect(center=(WIN_WIDTH // 2, 120)))
        
        # Draw Buttons
        for btn, text_str in [(continue_button, "CONTINUE"), (restart_button, "RESTART"), (menu_button, "MAIN MENU"), (quit_button, "QUIT")]:
            if btn.collidepoint(mouse_pos):
                pygame.draw.rect(win, HOVER_COLOR, btn, border_radius=10)
            else:
                pygame.draw.rect(win, WHITE, btn, border_radius=10)
            pygame.draw.rect(win, BLACK, btn, 3, border_radius=10)
            
            text = pause_button_font.render(text_str, True, BLACK)
            win.blit(text, text.get_rect(center=btn.center))
        
        pygame.display.update()

    pygame.mixer.music.unpause() # Resume music
    
    # If we continue or restart, lock the mouse again (important for Linux/Pygame behavior)
    if choice == "continue" or choice == "restart":
        pygame.mouse.set_visible(False)
        pygame.event.set_grab(True)
        
    return choice