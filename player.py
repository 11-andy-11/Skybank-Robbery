import pygame
from settings import *

class Player(object):
    def __init__(self, x, y, width, height):
        # Player position and size
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vel = 5  # Movement speed

        # Player health
        self.health = 100  # Current life
        self.max_health = 130  # Absolute maximum life
        self.current_max = 100  # Current maximum life (may increase gradually)

        # Player ammo
        self.ammo = 25
        self.max_ammo = 25

        # Hitbox for collision
        self.hitbox = (self.x, self.y, self.width, self.height)

        # For animation
        self.flightCount = 0
        self.up = False
        self.down = False
        self.flying_straight = True

        # Loading images for the flight up.
        self.flyUp_imgs = []
        for img in FLY_UP_IMGS:
            self.flyUp_imgs.append(pygame.transform.scale(img, (self.width, self.height)))

        # Loading images for the flight down
        self.flyDown_imgs = []
        for img in FLY_DOWN_IMGS:
            self.flyDown_imgs.append(pygame.transform.scale(img, (self.width, self.height)))

        # The image for straight flight
        self.flyStraight_img = pygame.transform.scale(FLY_STRAIGHT_IMG, (self.width, self.height))

    def draw(self, win):
        if self.up:
            # Safety: If somehow it jumped over 8, we bring it back to 8
            if self.flightCount > 8:
                self.flightCount = 8

            # Current image 
            self.image = self.flyUp_imgs[self.flightCount]
            
            # We increase the counter only if we haven't reached the last picture (index 8)
            if self.flightCount < 8:
                self.flightCount += 1

        elif self.down:
            if self.flightCount > 8:
                self.flightCount = 8

            self.image = self.flyDown_imgs[self.flightCount]
            
            if self.flightCount < 8:
                self.flightCount += 1

        else:
           
            # Reset count when the plane flights straight
            self.flightCount = 0
            self.image = self.flyStraight_img
        
        # Draw the image that was chosen above in the if/else
        win.blit(self.image, (self.x, self.y))

        # Calculate how many pixels represent 1 life point
        pixels_per_hp = self.width / 100

        # Draw the red bar (background, current maximum life limit)
        red_bar_width = self.current_max * pixels_per_hp
        pygame.draw.rect(win, (255,0,0), (self.x, self.y - 20, red_bar_width, 10))

        # Draw the green bar (current health)
        green_bar_width = self.health * pixels_per_hp

        if green_bar_width > red_bar_width:
            green_bar_width = red_bar_width

        if self.health > 0:
            pygame.draw.rect(win, (0,128,0), (self.x, self.y - 20, green_bar_width, 10))

        # Update the hitbox, in case the position changed
        self.hitbox = (self.x, self.y, self.width, self.height)

    def take_damage(self, amount):
        # Decrease health only if the player still has health
        if self.health > 0:
            self.health -= amount
            if self.health < 0:
                self.health = 0
        print(f"Hit! Remaining health: {self.health}")

    def add_health(self, amount):
        # If already at max health, do not add anything
        if self.health >= self.max_health:
            return False

        # Add health
        self.health += amount
        if self.health > self.current_max:
            self.current_max = self.health

        if self.health > self.max_health:
            self.health = self.max_health
        if self.current_max > self.max_health:
            self.current_max = self.max_health

        return True

    def add_ammo(self, amount):
        # If we are not already at max ammo, we can add more
        if self.ammo < self.max_ammo:
            self.ammo += amount
            if self.ammo > self.max_ammo:
                self.ammo = self.max_ammo
            return True
        return False