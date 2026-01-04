import pygame
from settings import *

class Player(object):
    def __init__(self, x, y, width, height):
        # Pozitia si dimensiunea jucatorului
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vel = 5  # Viteza de miscare

        # Viata jucatorului
        self.health = 100  # Viata curenta
        self.max_health = 130  # Viata maxima absoluta
        self.current_max = 100  # Viata maxima actuala (poate creste treptat)

        # Munitia jucatorului
        self.ammo = 25
        self.max_ammo = 25

        # Hitbox pentru coliziuni
        self.hitbox = (self.x, self.y, self.width, self.height)

        # Pentru animatie
        self.flightCount = 0
        self.up = False
        self.down = False
        self.flying_straight = True

        # Incarcam imaginile pentru zbor in sus
        self.flyUp_imgs = []
        for img in FLY_UP_IMGS:
            self.flyUp_imgs.append(pygame.transform.scale(img, (self.width, self.height)))

        # Incarcam imaginile pentru zbor in jos
        self.flyDown_imgs = []
        for img in FLY_DOWN_IMGS:
            self.flyDown_imgs.append(pygame.transform.scale(img, (self.width, self.height)))

        # Imaginea pentru zbor drept
        self.flyStraight_img = pygame.transform.scale(FLY_STRAIGHT_IMG, (self.width, self.height))

    def draw(self, win):
        # Daca s-au afisat toate cadrele animatiei, revenim la inceput
        if self.flightCount + 1 >= 27:
            self.flightCount = 0

        # In functie de directie, desenam imaginea corespunzatoare
        if self.up:
            win.blit(self.flyUp_imgs[self.flightCount // 3], (self.x, self.y))
            self.flightCount += 1
        elif self.down:
            win.blit(self.flyDown_imgs[self.flightCount // 3], (self.x, self.y))
            self.flightCount += 1
        else:
            win.blit(self.flyStraight_img, (self.x, self.y))
            self.flightCount = 0

        # Calculam cate pixeli reprezinta 1 punct de viata
        pixels_per_hp = self.width / 100

        # Desenam bara rosie (background, limita maxima curenta de viata)
        red_bar_width = self.current_max * pixels_per_hp
        pygame.draw.rect(win, (255,0,0), (self.x, self.y - 20, red_bar_width, 10))

        # Desenam bara verde (viata curenta)
        green_bar_width = self.health * pixels_per_hp

        if green_bar_width > red_bar_width:
            green_bar_width = red_bar_width

        if self.health > 0:
            pygame.draw.rect(win, (0,128,0), (self.x, self.y - 20, green_bar_width, 10))

        # Actualizam hitbox-ul, in caz ca s-a modificat pozitia
        self.hitbox = (self.x, self.y, self.width, self.height)

    def take_damage(self, amount):
        # Scadem viata doar daca jucatorul mai are viata
        if self.health > 0:
            self.health -= amount
            if self.health < 0:
                self.health = 0
        print(f"Lovit! Viata ramasa: {self.health}")

    def add_health(self, amount):
        # Daca deja are viata maxima, nu se adauga nimic
        if self.health >= self.max_health:
            return False

        # Adaugam viata
        self.health += amount
        if self.health > self.current_max:
            self.current_max = self.health

        if self.health > self.max_health:
            self.health = self.max_health
        if self.current_max > self.max_health:
            self.current_max = self.max_health

        return True

    def add_ammo(self, amount):
        # Daca nu avem deja munitie maxima, putem adauga
        if self.ammo < self.max_ammo:
            self.ammo += amount
            if self.ammo > self.max_ammo:
                self.ammo = self.max_ammo
            return True
        return False