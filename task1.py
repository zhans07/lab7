import pygame
from datetime import datetime

pygame.init()

a = pygame.image.load("micky.jpg")  
b = a.get_rect()

screen = pygame.display.set_mode((b.width, b.height))

right = pygame.image.load("right.png") 
left = pygame.image.load("left.png") 

c = (b.width // 2, b.height // 2)

d = True
while d:
    for i  in pygame.event.get():
        if i.type == pygame.QUIT:
            d = False

    now = datetime.now()
    e = now.minute
    f = now.second

    minn = -e* 6  
    secc = -f * 6  

    x = pygame.transform.rotate(right, minn)
    y = pygame.transform.rotate(left, secc)

    screen.blit(a, (0, 0))

    minute_rect = x.get_rect(center=c)
    second_rect = y.get_rect(center=c)
    screen.blit(x, minute_rect)
    screen.blit(y, second_rect)

    pygame.display.flip()

pygame.quit()

