import pygame

scr_w = 800
scr_h = 600

pygame.init()
screen = pygame.display.set_mode((scr_w, scr_h))
pygame.display.set_caption("Bouncing Image")

image = pygame.image.load(r'E:\python\pygame\batman.jpeg')
img_w = 150
img_h = 190
image = pygame.transform.scale(image, (img_w, img_h))

x = 400
y = 300
x_speed = 5
y_speed = 5

bg_color = (0, 255, 255)

running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    x += x_speed
    y += y_speed

    if x <= 0:
        x = 0
        x_speed = -x_speed

    if x + img_w >= scr_w:
        x = scr_w - img_w
        x_speed = -x_speed

    if y <= 0:
        y = 0
        y_speed = -y_speed

    if y + img_h >= scr_h:
        y = scr_h - img_h
        y_speed = -y_speed

    screen.fill(bg_color)
    screen.blit(image, (x, y))
    pygame.display.update()

pygame.quit()