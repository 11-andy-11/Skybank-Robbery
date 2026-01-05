import pygame
import random
from settings import WIN_WIDTH, WIN_HEIGHT
from bomb import Bomb
from coin import Coin
from ammo_pack import AmmoPack
from health_pack import HealthPack

def try_spawn_bomb(bombs):
        # The dimension of the bomb is choosen random
        size_choice = random.choice(['small', 'small', 'medium', 'medium', 'large']) 
        temp_bomb = Bomb(WIN_WIDTH + 50, 0, size_choice) 
        
        # Try 5 times to find a valid position without overlap
        for _ in range(5):
            rand_y = random.randrange(50, WIN_HEIGHT - temp_bomb.height - 50)
            new_rect = pygame.Rect(WIN_WIDTH, rand_y, temp_bomb.width, temp_bomb.height)
            
            collision = False
            for b in bombs:
                existing_rect = pygame.Rect(b.x, b.y, b.width, b.height)
                # Check collision with a buffer (inflate) to ensure spacing between bombs
                if new_rect.colliderect(existing_rect.inflate(50, 50)):
                    collision = True
                    break
            
            if not collision:
                bombs.append(Bomb(WIN_WIDTH, rand_y, size_choice))
                break

def try_spawn_pickup(pickups, bombs):
        size_choice = random.choice(['small', 'small', 'small', 'medium', 'medium', 'large'])
        type_choice = random.choice(['coin', 'coin', 'coin', 'ammo', 'health', 'health'])
        
        # Create a TEMPORARY object to get its specific dimensions (width/height)
        # We place it initially at Y=0; we will move it later when testing positions.
        temp_pickup = None
        spawn_x = WIN_WIDTH + 50

        if type_choice == 'coin':
            temp_pickup = Coin(spawn_x, 0, size_choice)
        elif type_choice == 'ammo':
            temp_pickup = AmmoPack(spawn_x, 0, size_choice) 
        elif type_choice == 'health':
            temp_pickup = HealthPack(spawn_x, 0, size_choice)
        
        # Try 5 times to find a valid position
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
