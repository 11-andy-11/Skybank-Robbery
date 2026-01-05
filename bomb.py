import pygame
import os
from settings import *

class Bomb(object):
    def __init__(self, x, y, size_type):
        self.x = x
        self.y = y
        self.size_type = size_type
        
        if self.size_type == 'small':
            self.width = 40
            self.height = 40
            self.health = 3
            self.max_health = 3
            self.damage = 10     # Small damage
            self.vel = 8         # Small ones are faster
        elif self.size_type == 'medium':
            self.width = 64
            self.height = 64
            self.health = 5
            self.max_health = 5
            self.damage = 20     # Medium damage
            self.vel = 6
        else:
            self.width = 90
            self.height = 90
            self.health = 7
            self.max_health = 7
            self.damage = 35     # High damage
            self.vel = 4         # Large ones are slower

        # Set the Hitbox
        self.hitbox = (self.x, self.y, self.width, self.height)

        # Use BOMB_IMG from settings and scale it
        if 'BOMB_IMG' in globals() and BOMB_IMG:
            self.image = pygame.transform.scale(BOMB_IMG, (self.width, self.height))
        else:
            try:
                base_img = pygame.image.load(os.path.join(ASSET_DIR, 'bomb.png'))
                self.image = pygame.transform.scale(base_img, (self.width, self.height))
            except Exception as e:
                print(f"Bomb image error: {e}")
                self.image = pygame.Surface((self.width, self.height))
                self.image.fill((255, 0, 0))

    def draw(self, win):
        # Draw the bomb
        win.blit(self.image, (self.x, self.y))
        
        # Draw the Bomb's Health Bar
        # Background bar (red)
        bar_width = self.width
        bar_height = 5
        pygame.draw.rect(win, (255, 0, 0), (self.x, self.y - 10, bar_width, bar_height))
        
        # Current health bar (green)
        if self.max_health > 0:
            health_ratio = self.health / self.max_health
            current_bar_width = bar_width * health_ratio
            pygame.draw.rect(win, (0, 128, 0), (self.x, self.y - 10, current_bar_width, bar_height))

    def move(self):
        self.x = self.x - self.vel
        self.hitbox = (self.x, self.y, self.width, self.height)

    def hit(self):
        # Returns True if the bomb is destroyed
        if self.health > 0:
            self.health = self.health - 1
        return self.health <= 0