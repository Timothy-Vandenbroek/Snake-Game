import pygame
from settings import SCREEN_DIMENSIONS, SPAWN_APPLE, APPLE_SPAWN_RATE, TILES_XY

def blitText(text: str, location, rgb, fontSize: int, delay: int, screen: pygame.display):
    text_surface = pygame.font.Font(pygame.font.get_default_font(), fontSize).render(text, True, rgb)
    screen.blit(text_surface, location)
    if(delay > 0):
        pygame.display.flip()
        pygame.time.delay(delay)

def drawBorders(screen: pygame.display, screenDimensions: int):
    for i in range(0, int(screenDimensions/TILES_XY) + 1, 1):
        pygame.draw.rect(screen, "white", (TILES_XY*i, 0, 1, screenDimensions)) #draws vertical line
        pygame.draw.rect(screen, "white", (0, TILES_XY*i, screenDimensions, 1)) #draws horizontal line

def isOutOfBounds(head):
    return (head.rect.x < 0 or head.rect.x > SCREEN_DIMENSIONS) or (head.rect.y < 0 or head.rect.y > SCREEN_DIMENSIONS)

def startAppleSpawning():
    pygame.time.set_timer(SPAWN_APPLE, int((1/APPLE_SPAWN_RATE)*60*1000), int(SCREEN_DIMENSIONS/TILES_XY)**2 - 1) #Setting up the periodic event for generating apples

def stopAppleSpawning():
    pygame.time.set_timer(SPAWN_APPLE, 0, 0)