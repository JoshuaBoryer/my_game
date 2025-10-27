import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("2D RPG Prototype")
clock = pygame.time.Clock()
running = True

WIDTH, HEIGHT = 800, 600

player_pos = [100, 100]
player_color = (0, 255, 0)              
player_radius = 10                    
player_speed = 5

enemy_color = (255, 0, 0)              
enemy_radius = 10
num_enemies = 5
enemies = []

for _ in range(num_enemies):
    x = random.randint(enemy_radius, WIDTH - enemy_radius)
    y = random.randint(enemy_radius, HEIGHT - enemy_radius)
    enemies.append([x, y])

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_pos[0] -= 5
    if keys[pygame.K_RIGHT]:
        player_pos[0] += 5
    if keys[pygame.K_UP]:
        player_pos[1] -= 5 
    if keys[pygame.K_DOWN]:
        player_pos[1] += 5

    for enemy in enemies:
        dx = player_pos[0] - enemy[0]
        dy = player_pos[1] - enemy[1]
        distance = (dx**2 + dy**2)**0.5
        if distance < player_radius + enemy_radius:
            print("You died!")

    screen.fill((0, 0, 0)) 
    pygame.draw.circle(screen, player_color, player_pos, player_radius)

    for enemy in enemies:
        pygame.draw.circle(screen, enemy_color, enemy, enemy_radius)

    pygame.display.flip()  
    clock.tick(60)

pygame.quit()