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
        # --- LOGICA PENTRU URCARE (UP) ---
        if self.up:
            # Siguranță: Dacă cumva a sărit peste 8, îl aducem înapoi la 8
            if self.flightCount > 8:
                self.flightCount = 8

            # 1. Alegem imaginea curentă (folosim direct contorul ca index)
            # Folosim numele corect: self.flyUp_imgs
            self.image = self.flyUp_imgs[self.flightCount]
            
            # 2. Creștem contorul DOAR dacă nu am ajuns la ultima poză (index 8)
            # Asta face ca animația să se blocheze la maxim (45 grade) cât timp ții apăsat
            if self.flightCount < 8:
                self.flightCount += 1

        # --- LOGICA PENTRU COBORÂRE (DOWN) ---
        elif self.down:
            if self.flightCount > 8:
                self.flightCount = 8

            # Folosim numele corect: self.flyDown_imgs
            self.image = self.flyDown_imgs[self.flightCount]
            
            # La fel, blocăm la ultima poză
            if self.flightCount < 8:
                self.flightCount += 1

        # --- LOGICA DE RESETARE (STRAIGHT) ---
        else:
            # Când iei degetul, resetăm la 0.
            # Astfel, data viitoare când apeși, animația începe iar de la 15 grade.
            self.flightCount = 0
            
            # Folosim numele corect: self.flyStraight_img
            self.image = self.flyStraight_img

        # --- DESENAREA FINALĂ ---
        # Desenăm imaginea care a fost aleasă mai sus în if/else
        win.blit(self.image, (self.x, self.y))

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