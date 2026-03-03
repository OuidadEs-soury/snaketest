import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

snake = [(100, 100)]
snake_dir = (20, 0)
food = (random.randrange(0, WIDTH, 20), random.randrange(0, HEIGHT, 20))

running = True

while running:
    screen.fill((30, 30, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        snake_dir = (0, -20)
    if keys[pygame.K_DOWN]:
        snake_dir = (0, 20)
    if keys[pygame.K_LEFT]:
        snake_dir = (-20, 0)
    if keys[pygame.K_RIGHT]:
        snake_dir = (20, 0)

    head = (snake[0][0] + snake_dir[0], snake[0][1] + snake_dir[1])
    snake.insert(0, head)

    if head == food:
        food = (random.randrange(0, WIDTH, 20), random.randrange(0, HEIGHT, 20))
    else:
        snake.pop()

    for segment in snake:
        pygame.draw.rect(screen, (0, 200, 0), (*segment, 20, 20))

    pygame.draw.rect(screen, (200, 0, 0), (*food, 20, 20))

    pygame.display.update()
    clock.tick(10)

pygame.quit()