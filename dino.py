import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dino Game")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)

clock = pygame.time.Clock()

# Dino
dino = pygame.Rect(50, 300, 40, 40)
velocity_y = 0
gravity = 1
jumping = False

# Obstacles
obstacles = []

score = 0
font = pygame.font.SysFont(None, 40)

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not jumping:
                velocity_y = -15
                jumping = True

    # Dino physics
    velocity_y += gravity
    dino.y += velocity_y

    if dino.y >= 300:
        dino.y = 300
        velocity_y = 0
        jumping = False

    # Create obstacles
    if random.randint(1, 60) == 1:
        obstacles.append(pygame.Rect(WIDTH, 300, 20, 50))

    # Move obstacles
    for obs in obstacles[:]:
        obs.x -= 8

        if obs.x < -20:
            obstacles.remove(obs)
            score += 1

        if dino.colliderect(obs):
            print("Game Over!")
            print("Score:", score)
            running = False

    # Draw
    screen.fill(WHITE)

    pygame.draw.line(screen, BLACK, (0, 350), (WIDTH, 350), 3)
    pygame.draw.rect(screen, GREEN, dino)

    for obs in obstacles:
        pygame.draw.rect(screen, BLACK, obs)

    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (650, 20))

    pygame.display.update()

pygame.quit()
