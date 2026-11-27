from random import randint
import data
import pygame
import methods1
from methods1 import create_apple

pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((data.WIDTH, data.HEIGHT))
done = True
while done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = False

    screen.fill((0, 0, 0))

    move = pygame.key.get_pressed()
    if move[pygame.K_UP]: data.y -= 10
    elif move[pygame.K_DOWN]: data.y += 10
    elif move[pygame.K_LEFT]: data.x -= 10
    elif move[pygame.K_RIGHT]: data.x += 10
    elif move[pygame.K_SPACE]: data.apple_on_board1 = False
    create_apple()
    pygame.draw.rect(screen,(255,0,0),pygame.Rect(data.x_apple, data.y_apple, 30,30))
    
    if data.x < data.x_apple + 30 and data.x + 30 > data.x_apple and data.y < data.y_apple + 30 and data.y + 30 > data.y_apple:
        data.apple_on_board1 = False
        create_apple()
        pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(data.x_apple, data.y_apple, 30, 30))
        data.Score += 1




    if data.y >= data.HEIGHT:
        data.y -= (data.HEIGHT+data.snake_y)
    elif data.y <= - data.snake_y:
        data.y += (data.HEIGHT + data.snake_y)
    elif data.x >= data.WIDTH:
        data.x -= (data.WIDTH + data.snake_x)
    elif data.x <= -data.snake_x:
        data.x += (data.WIDTH + data.snake_x)




    pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(data.x, data.y, data.snake_x, data.snake_y))
    pygame.display.flip()
    clock.tick(data.FPS)


