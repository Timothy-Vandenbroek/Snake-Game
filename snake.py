import pygame
from settings import UP, DOWN, LEFT, RIGHT, TILES_XY

class Snake(pygame.sprite.Sprite):
    snake = []
    def __init__(self, x, y, dir, frozen):
        super().__init__()
        self.image = pygame.Surface([TILES_XY, TILES_XY])
        self.image.fill("white")
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.prevDir = None
        self.dir = dir
        self.isFrozen = frozen
        Snake.snake.append(self)
    
    def set_dir(keys):
        Snake.snake[0].prevDir = Snake.snake[0].dir
        if((keys[pygame.K_w] or keys[pygame.K_UP]) and Snake.snake[0].dir != DOWN):
            Snake.snake[0].dir = UP

        elif((keys[pygame.K_s] or keys[pygame.K_DOWN]) and Snake.snake[0].dir != UP):
            Snake.snake[0].dir = DOWN

        elif((keys[pygame.K_d] or keys[pygame.K_RIGHT]) and Snake.snake[0].dir != LEFT):
            Snake.snake[0].dir = RIGHT

        elif((keys[pygame.K_a] or keys[pygame.K_LEFT]) and Snake.snake[0].dir != RIGHT):
            Snake.snake[0].dir = LEFT

    def move(self):
        if(self.dir == UP):
            self.rect.y -= TILES_XY
        if(self.dir == DOWN):
            self.rect.y += TILES_XY
        if(self.dir == RIGHT):
            self.rect.x += TILES_XY
        if(self.dir == LEFT):
            self.rect.x -= TILES_XY

    def moveWholeSnake():
        Snake.snake[0].move()
        for i in range(1, len(Snake.snake), 1):
            if Snake.snake[i].isFrozen:
                Snake.snake[i].isFrozen = False
                continue
            Snake.snake[i].prevDir = Snake.snake[i].dir
            Snake.snake[i].dir =  Snake.snake[i-1].prevDir
            Snake.snake[i].move()

    def appendSnakePart(body: pygame.sprite.Group):
        snakePart = Snake(Snake.snake[-1].rect.x, Snake.snake[-1].rect.y, Snake.snake[-1].dir, True)
        body.add(snakePart)
        