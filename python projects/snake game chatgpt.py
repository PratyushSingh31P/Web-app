import pygame
import time
import random

# Initialize pygame
pygame.init()

# Game window size
width = 600
height = 400

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)

# Snake settings
block_size = 10
speed = 15

# Font settings
font = pygame.font.SysFont("bahnschrift", 25)

# Create game window
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game by ChatGPT")

# Clock for controlling speed
clock = pygame.time.Clock()

def show_score(score):
    value = font.render("Score: " + str(score), True, white)
    screen.blit(value, [10, 10])

def draw_snake(block_size, snake_list):
    for block in snake_list:
        pygame.draw.rect(screen, green, [block[0], block[1], block_size, block_size])

def game_loop():
    game_over = False
    game_close = False

    # Initial position
    x = width / 2
    y = height / 2

    # Movement variables
    dx = 0
    dy = 0

    # Snake body
    snake_list = []
    length = 1

    # Food position
    food_x = round(random.randrange(0, width - block_size) / 10.0) * 10.0
    food_y = round(random.randrange(0, height - block_size) / 10.0) * 10.0

    while not game_over:
        while game_close:
            screen.fill(black)
            message = font.render("Game Over! Press R to Restart or Q to Quit", True, red)
            screen.blit(message, [width / 6, height / 3])
            show_score(length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_r:
                        game_loop()

        # Control snake movement
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx = -block_size
                    dy = 0
                elif event.key == pygame.K_RIGHT:
                    dx = block_size
                    dy = 0
                elif event.key == pygame.K_UP:
                    dx = 0
                    dy = -block_size
                elif event.key == pygame.K_DOWN:
                    dx = 0
                    dy = block_size

        # Move snake
        x += dx
        y += dy

        # Check for collisions
        if x >= width or x < 0 or y >= height or y < 0:
            game_close = True

        screen.fill(black)
        pygame.draw.rect(screen, red, [food_x, food_y, block_size, block_size])
        snake_head = []
        snake_head.append(x)
        snake_head.append(y)
        snake_list.append(snake_head)

        if len(snake_list) > length:
            del snake_list[0]

        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        draw_snake(block_size, snake_list)
        show_score(length - 1)
        pygame.display.update()

        # Eat food
        if x == food_x and y == food_y:
            food_x = round(random.randrange(0, width - block_size) / 10.0) * 10.0
            food_y = round(random.randrange(0, height - block_size) / 10.0) * 10.0
            length += 1

        clock.tick(speed)

    pygame.quit()
    quit()

game_loop()
