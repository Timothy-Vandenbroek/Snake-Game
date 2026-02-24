import pygame
import pygame.font
from game import Game
from snake import Snake
from settings import RIGHT, SCREEN_DIMENSIONS

# pygame setup
pygame.init()
pygame.font.init()
screen = pygame.display.set_mode((SCREEN_DIMENSIONS, SCREEN_DIMENSIONS))
clock = pygame.time.Clock()
running = True
gameOn = False
mainMenu = True

head = Snake(0, 0, RIGHT, True)
body = pygame.sprite.Group()

apples = pygame.sprite.Group()

while running:

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")

    if(mainMenu):
        running, gameOn, mainMenu = Game.main_menu(screen)
    elif(gameOn):
        running, gameOn = Game.game(body, screen, head, apples)
    else:
        running = Game.gameOver(screen)
        mainMenu = True

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.font.quit()
pygame.quit()