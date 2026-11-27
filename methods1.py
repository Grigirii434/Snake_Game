import data
from random import randint
def create_apple():
    if not data.apple_on_board1:
        data.x_apple = randint(0, data.WIDTH - data.snake_x)
        data.y_apple = randint(data.snake_y, data.HEIGHT)
        data.apple_on_board1 = True


