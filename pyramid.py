from graphics import Canvas
import random
    
CANVAS_WIDTH = 600      # Width of drawing canvas in pixels
CANVAS_HEIGHT = 300     # Height of drawing canvas in pixels

BRICK_WIDTH	= 30        # The width of each brick in pixels
BRICK_HEIGHT = 12       # The height of each brick in pixels
BRICKS_IN_BASE = 14     # The number of bricks in the base
BASE_WIDTH = BRICKS_IN_BASE * BRICK_WIDTH #The width of total bricks in pixels
FIRST_X = (CANVAS_WIDTH - BASE_WIDTH) /2 #Start point of centered bricks
FIRST_Y = CANVAS_HEIGHT - BRICK_HEIGHT #Y1 for brick height 

def main():
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
    create_first_row(canvas)
    create_pyramid(canvas)

def create_pyramid(canvas):
    for row in range (1, BRICKS_IN_BASE):
        fila_x = FIRST_X + row * (BRICK_WIDTH / 2)
        fila_y = FIRST_Y - row * BRICK_HEIGHT
        color = random_color()
        for i in range (BRICKS_IN_BASE - row):
            canvas.create_rectangle(
            fila_x + i * BRICK_WIDTH,
            fila_y,
            fila_x + i * BRICK_WIDTH + BRICK_WIDTH,
            fila_y + BRICK_HEIGHT,
            color,
            "blue"
            )

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return f'#{r:02x}{g:02x}{b:02x}'

def create_first_row(canvas):
    for i in range (BRICKS_IN_BASE):
        canvas.create_rectangle(
        FIRST_X + (i * BRICK_WIDTH),
        FIRST_Y,
        FIRST_X + BRICK_WIDTH + (i * BRICK_WIDTH),
        FIRST_Y + BRICK_HEIGHT,
        "light green",
        "blue"
        )


if __name__ == '__main__':
    main()