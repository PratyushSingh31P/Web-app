import pygame
import random

# Initialize pygame
pygame.init()

# Game window size
width = 600
height = 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Simple Car Racing Game")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (200, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)

# Load car image
car_width = 50
car_height = 70
player_car = pygame.image.load("car.png")  # Replace with a car image or use a colored rectangle
player_car = pygame.transform.scale(player_car, (car_width, car_height))

# Car position
car_x = width // 2 - car_width // 2
car_y = height - 100
car_speed = 5

# Obstacle settings
obstacle_width = 50
obstacle_height = 70
obstacle_x = random.randint(0, width - obstacle_width)
obstacle_y = -obstacle_height
obstacle_speed = 5

# Score
score = 0
font = pygame.font.SysFont("Arial", 24)

# Game loop
running = True
while running:
    screen.fill(black)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move car
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and car_x > 0:
        car_x -= car_speed
    if keys[pygame.K_RIGHT] and car_x < width - car_width:
        car_x += car_speed

    # Move obstacle
    obstacle_y += obstacle_speed

    # Respawn obstacle
    if obstacle_y > height:
        obstacle_y = -obstacle_height
        obstacle_x = random.randint(0, width - obstacle_width)
        score += 1  # Increase score

    # Collision detection
    if car_y < obstacle_y + obstacle_height and car_y + car_height > obstacle_y:
        if car_x < obstacle_x + obstacle_width and car_x + car_width > obstacle_x:
            running = False  # End game on collision

    # Draw car and obstacle
    screen.blit(player_car, (car_x, car_y))
    pygame.draw.rect(screen, red, (obstacle_x, obstacle_y, obstacle_width, obstacle_height))

    # Display score
    score_text = font.render("Score: " + str(score), True, white)
    screen.blit(score_text, (10, 10))

    # Update display
    pygame.display.update()

    # Control game speed
    pygame.time.delay(30)

pygame.quit()
