import pygame
import sys

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Game Screen with Pygame")

clock = pygame.time.Clock()

font_large = pygame.font.Font(None, 72)
font_small = pygame.font.Font(None, 36)

running = True
while running:

    clock.tick(60)  # 60 FPS
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)

    pygame.draw.rect(screen, BLUE, (50, 100, 150, 100))

    pygame.draw.rect(screen, RED, (300, 150, 200, 120))

    pygame.draw.rect(screen, GREEN, (550, 100, 150, 100))

    pygame.draw.rect(screen, YELLOW, (150, 400, 200, 100), 5)

    title_text = font_large.render("Game Screen", True, BLACK)
    screen.blit(title_text, (200, 20))

    subtitle_text = font_small.render("Rectangles and Text Example", True, BLUE)
    screen.blit(subtitle_text, (180, 320))

    rect_info = font_small.render("Blue   Red   Green", True, BLACK)
    screen.blit(rect_info, (180, 250))

    instructions = font_small.render("Close window to exit", True, RED)
    screen.blit(instructions, (200, 520))

    pygame.display.flip()

pygame.quit()
sys.exit()