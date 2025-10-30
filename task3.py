import pygame
pygame.init()

wid = 600
hei = 600
screen = pygame.display.set_mode((600, 600))

white = (255, 255, 255)
red = (255, 0, 0)

x = wid // 2
y = hei // 2
rad = 25
move = 20  

a = True
while a:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            a = False

        if i.type == pygame.KEYDOWN:
            if i.key == pygame.K_UP:
                if y - move - rad >= 0:  
                    y -= move

            elif i.key == pygame.K_DOWN:
                if y + move + rad <= hei:
                    y += move

            elif i.key == pygame.K_LEFT:
                if x - move - rad >= 0:
                    x -= move

            elif i.key == pygame.K_RIGHT:
                if x + move + rad <= wid:
                    x += move

    # Экранды тазалау
    screen.fill(white)

    # Допты салу
    pygame.draw.circle(screen, red, (x, y), rad)

    # Экранға өзгерістерді шығару
    pygame.display.flip()

pygame.quit()
