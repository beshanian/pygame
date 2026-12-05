import pygame as pg

FPS = 60
WIN_WIDTH, WIN_HEIGHT = 1000, 600
CANNON_WIDTH, CANNON_HEIGHT = WIN_HEIGHT * 1 / 4, WIN_HEIGHT * 1 / 4
BLACK, WHITE = (0, 0, 0), (255, 255, 255)
NIGHT_RED, NIGHT_GREEN, NIGHT_BLUE = (173, 76, 68), (68, 89, 60), (58, 88, 112)
GREY = (120, 103, 103)
GOLD_YELLOW = (173, 164, 106)
BROWN = (56, 31, 31)

pg.init()
screen = pg.display.set_mode((WIN_WIDTH, WIN_HEIGHT))  # экран
pg.display.set_caption("Игра")
clock = pg.time.Clock()

# слой №1 - статичный фон:
background = pg.Surface((WIN_WIDTH, WIN_HEIGHT))
# здесь нужен слой, так как мы не хотим перерисовывать по примитивам такой фон
background.fill(BROWN)
pg.draw.rect(background, GREY, (0, WIN_HEIGHT * 0.5 / 4, WIN_WIDTH, WIN_HEIGHT * 1 / 4))
pg.draw.rect(background, GREY, (0, WIN_HEIGHT * 2.5 / 4, WIN_WIDTH, WIN_HEIGHT * 1 / 4))


r1 = 50
circle1_x = CANNON_WIDTH / 2
circle1_y = CANNON_HEIGHT / 2

r2 = 30
circle2_x = CANNON_WIDTH / 2
circle2_y = CANNON_HEIGHT / 2

circle1 = pg.Surface((CANNON_WIDTH, CANNON_HEIGHT), pg.SRCALPHA)  # создаём поверхность с альфа-каналом
pg.draw.circle(circle1, (*NIGHT_GREEN, 125), (circle1_x, circle1_y), r1)

circle2 = pg.Surface((CANNON_WIDTH, CANNON_HEIGHT) ,pg.SRCALPHA)
pg.draw.circle(circle2, (*NIGHT_RED, 126),(circle2_x, circle2_y), r2)

step1 = 3
step2 = 3.5

screen.blit(background, (0, 0))  # наносим первым слоем
screen.blit(circle1, (circle1_x, circle1_y))  # наносим вторым слоем
screen.blit(circle2, (circle2_x, circle2_y))
pg.display.update()  # обновляем окно, чтобы отобразить

flag_play = True
while flag_play:
    clock.tick(FPS)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
    if not flag_play:
        break

    circle1_x += step1
    circle2_x += step2

    if circle1_x >= WIN_WIDTH + r1:
        circle1_x = WIN_WIDTH + r1
        circle1_y = WIN_HEIGHT * 2.5 / 4
        step1 = -step1
    if circle2_x >= WIN_WIDTH + r2:
        circle2_x = WIN_WIDTH + r2
        circle2_y = WIN_HEIGHT * 2.5 / 4
        step2 = -step2
    if circle1_x <= 0 - CANNON_WIDTH:
        circle1_x = 0 - CANNON_WIDTH
        circle1_y = WIN_HEIGHT * 0.5 / 4
        step1 = -step1
    if circle2_x <= 0 - CANNON_WIDTH:
        circle2_x = 0 - CANNON_WIDTH
        circle2_y = WIN_HEIGHT * 0.5 / 4
        step2 = -step2

    # отрисовка:
    screen.blit(background, (0, 0))
    screen.blit(circle1, (circle1_x, circle1_y))
    screen.blit(circle2, (circle2_x, circle2_y))
    pg.display.update()
