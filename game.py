import pygame
import random
from snake import Snake
from apple import Apple
from settings import TILES_XY, SCREEN_DIMENSIONS, SPAWN_APPLE, RIGHT
from utils import drawBorders, blitText, isOutOfBounds, startAppleSpawning, stopAppleSpawning

class Game():

    def main_menu(screen: pygame.display):

        blitText("Press Space to Play", (int(SCREEN_DIMENSIONS/4), int(SCREEN_DIMENSIONS/4)), (211, 211, 211), int(SCREEN_DIMENSIONS/16), 0, screen)

        if(pygame.key.get_pressed()[pygame.K_SPACE]):
            startAppleSpawning()
            return True, True, False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False, False, False

        return True, False, True

    def game(body: pygame.sprite.Group, screen: pygame.display, head: Snake, apples: pygame.sprite.Group):

        drawBorders(screen, SCREEN_DIMENSIONS)

        for i in pygame.sprite.groupcollide(pygame.sprite.GroupSingle(head), apples, False, True):
            Snake.appendSnakePart(body)
        for i in pygame.sprite.groupcollide(body, pygame.sprite.GroupSingle(head), False, False):
            if(Snake.snake[1] == i):
                break
            body.empty()
            apples.empty()
            head.rect.x = 0
            head.rect.y = 0
            head.dir = RIGHT
            head.isFrozen = True
            stopAppleSpawning()
            return True, False

        Snake.moveWholeSnake()

        if(isOutOfBounds(head)):
            body.empty()
            apples.empty()
            head.rect.x = 0
            head.rect.y = 0
            head.dir = RIGHT
            head.isFrozen = True
            stopAppleSpawning()
            return True, False

        body.draw(screen)
        apples.draw(screen)
        pygame.sprite.GroupSingle(head).draw(screen)

        keys = pygame.key.get_pressed()
        Snake.set_dir(keys)

        pygame.time.delay(100)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False, False
            if event.type == SPAWN_APPLE: #think about spawning on player
                ranTileX = round(random.random()*(SCREEN_DIMENSIONS/TILES_XY - 1))*TILES_XY
                ranTileY = round(random.random()*(SCREEN_DIMENSIONS/TILES_XY - 1))*TILES_XY
                apple = Apple(ranTileX, ranTileY, TILES_XY)
                apples.add(apple)
        
        return True, True
        
    def gameOver(screen: pygame.display):
        
        blitText("Game Over!", (int(SCREEN_DIMENSIONS/6), int(SCREEN_DIMENSIONS/4)), (211, 211, 211), int(SCREEN_DIMENSIONS/8), 5000, screen)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
        return True
    