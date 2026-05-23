import pygame
import random

pygame.init()


WIDTH, HEIGHT, SIZE, SPEED, FPS = 564, 600, 100, 5, 30
score, difficulty = 0, 5

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('voitures')
clock = pygame.time.Clock()


road = pygame.image.load('road.png')
car = pygame.transform.scale(pygame.image.load('car 2.jpg').convert_alpha(), (SIZE, SIZE))
enemy = pygame.transform.scale(pygame.image.load('car 2 - Copie.jpg').convert_alpha(), (SIZE, SIZE))

car_x, car_y = WIDTH // 2 - SIZE // 2, HEIGHT - SIZE
enemy_x, enemy_y = random.randint(0, WIDTH - SIZE), -SIZE

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    keys = pygame.key.get_pressed()
    car_x += (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * SPEED
    car_x = max(0, min(WIDTH - SIZE, car_x))

    enemy_y += difficulty
    if enemy_y > HEIGHT:
        enemy_y, enemy_x = -SIZE, random.randint(0, WIDTH - SIZE)
        difficulty += 0.5
        score += 1

    if pygame.Rect(car_x, car_y, SIZE, SIZE).colliderect(pygame.Rect(enemy_x, enemy_y, SIZE, SIZE)):
        pygame.quit()
        exit()

    screen.blit(road, (0, 0))
    screen.blit(enemy, (enemy_x, enemy_y))
    screen.blit(car, (car_x, car_y))
    pygame.font.init()
    font = pygame.font.Font(None, 24)
    screen.blit(font.render(f'Score: {score}', True, (255, 30, 90)), (10, 10))
    pygame.display.flip()
    clock.tick(FPS)
