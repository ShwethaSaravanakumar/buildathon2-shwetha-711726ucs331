
"""
SUBWAY RUNNER - Buildathon 2 Project

Controls:
LEFT / RIGHT : Change lanes
UP            : Jump over obstacles
SPACE         : Start or restart
"""

import random
import pygame

# ---------- Setup ----------
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Subway Runner")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours
BG = (25, 28, 40)
WHITE = (255, 255, 255)
BLUE = (50, 180, 255)
GOLD = (255, 210, 0)
RED = (240, 70, 70)
GREY = (90, 90, 100)
BLACK = (20, 20, 20)

PLAYER_SPEED = 7

# Three lane positions
LANES = [270, 375, 480]

# ---------- Reset Game ----------
def reset_game():
    global player, score, obstacles, coins
    global obstacle_timer, coin_timer, jump_timer
    global road_offset

    player = pygame.Rect(0, 0, 45, 55)
    player.centerx = LANES[1]
    player.bottom = HEIGHT - 30

    score = 0
    obstacles = []
    coins = []

    obstacle_timer = 0
    coin_timer = 0
    jump_timer = 0
    road_offset = 0


# ---------- Draw Text ----------
def draw_text(text, the_font, color, center_y):
    surface = the_font.render(text, True, color)
    screen.blit(
        surface,
        surface.get_rect(center=(WIDTH // 2, center_y))
    )


# ---------- Draw Road ----------
def draw_road():
    global road_offset

    screen.fill(BG)

    # Road
    pygame.draw.rect(
        screen, GREY,
        (210, 0, 380, HEIGHT)
    )

    # Lane markings
    road_offset += 8
    if road_offset >= 80:
        road_offset = 0

    for y in range(-80, HEIGHT, 80):
        actual_y = y + road_offset

        pygame.draw.rect(
            screen, WHITE,
            (335, actual_y, 5, 40)
        )

        pygame.draw.rect(
            screen, WHITE,
            (440, actual_y, 5, 40)
        )


# ---------- Start ----------
reset_game()

state = "start"
running = True

# ---------- Main Game Loop ----------
while running:

    # ===== EVENTS =====
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                if state in ("start", "game_over"):
                    reset_game()
                    state = "playing"

            if state == "playing":

                if event.key == pygame.K_LEFT:
                    if player.centerx == LANES[1]:
                        player.centerx = LANES[0]
                    elif player.centerx == LANES[2]:
                        player.centerx = LANES[1]

                if event.key == pygame.K_RIGHT:
                    if player.centerx == LANES[0]:
                        player.centerx = LANES[1]
                    elif player.centerx == LANES[1]:
                        player.centerx = LANES[2]

                if event.key == pygame.K_UP:
                    if jump_timer == 0:
                        jump_timer = 35

    # ===== UPDATE =====
    if state == "playing":

        # Increase score
        score += 1

        # Increase speed gradually
        speed = 6 + score // 500

        # Jump timer
        if jump_timer > 0:
            jump_timer -= 1

        # Create obstacles
        obstacle_timer += 1

        if obstacle_timer >= 45:
            lane = random.choice(LANES)

            obstacle = pygame.Rect(
                lane - 25, -60, 50, 50
            )

            obstacles.append(obstacle)
            obstacle_timer = 0

        # Create coins
        coin_timer += 1

        if coin_timer >= 35:
            lane = random.choice(LANES)

            coin = pygame.Rect(
                lane - 12, -30, 24, 24
            )

            coins.append(coin)
            coin_timer = 0

        # Move obstacles
        for obstacle in obstacles[:]:
            obstacle.y += speed

            # Collision with player
            if player.colliderect(obstacle):
                if jump_timer == 0:
                    state = "game_over"

            # Remove objects outside screen
            if obstacle.top > HEIGHT:
                obstacles.remove(obstacle)

        # Move coins
        for coin in coins[:]:
            coin.y += speed

            # Collect coins
            if player.colliderect(coin):
                score += 50
                coins.remove(coin)

            elif coin.top > HEIGHT:
                coins.remove(coin)

    # ===== DRAW =====
    if state == "start":

        draw_road()

        draw_text(
            "SUBWAY RUNNER",
            big_font, GOLD, 220
        )

        draw_text(
            "Use LEFT and RIGHT arrows to move",
            font, WHITE, 310
        )

        draw_text(
            "Press UP to jump over obstacles",
            font, WHITE, 355
        )

        draw_text(
            "Press SPACE to start",
            font, GOLD, 420
        )

    elif state == "playing":

        draw_road()

        # Draw obstacles
        for obstacle in obstacles:
            pygame.draw.rect(
                screen, RED,
                obstacle, border_radius=8
            )

        # Draw coins
        for coin in coins:
            pygame.draw.circle(
                screen, GOLD,
                coin.center, 12
            )

        # Draw player
        player_draw = player.copy()

        if jump_timer > 0:
            player_draw.y -= 35

        pygame.draw.rect(
            screen, BLUE,
            player_draw, border_radius=10
        )

        # Score
        screen.blit(
            font.render(
                f"Score: {score}",
                True, WHITE
            ),
            (20, 20)
        )

        screen.blit(
            font.render(
                "UP = Jump",
                True, WHITE
            ),
            (20, 60)
        )

    elif state == "game_over":

        draw_road()

        draw_text(
            "GAME OVER",
            big_font, RED, 230
        )

        draw_text(
            f"Your Score: {score}",
            font, WHITE, 320
        )

        draw_text(
            "Press SPACE to play again",
            font, GOLD, 390
        )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

