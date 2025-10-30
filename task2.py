import pygame

pygame.init()
pygame.mixer.init()

songs = ["Yenlik – Мен деп ойла.mp3", "Sen gana.mp3", "mot.mp3", "Hammali Navai.mp3"]
a = 0 

pygame.mixer.music.load(songs[a])

screen = pygame.display.set_mode((500, 200))

b = True
while b:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            b = False

        if i.type == pygame.KEYDOWN:
            if i.key == pygame.K_s:  
                pygame.mixer.music.play()  

            elif i.key == pygame.K_SPACE:
                if pygame.mixer.music.get_busy():
                    pygame.mixer.music.pause()
                else:
                    pygame.mixer.music.unpause()
            
            elif i.key == pygame.K_RIGHT:  
                a = (a + 1) % len(songs)
                pygame.mixer.music.load(songs[a])
                pygame.mixer.music.play()

            elif i.key == pygame.K_LEFT:  
                a = (a - 1) % len(songs)
                pygame.mixer.music.load(songs[a])
                pygame.mixer.music.play()

pygame.quit()
