import pygame
playing = False
paused = False
def egg(): 
    global playing
    global paused
    if playing == False:
        pygame.mixer.music.load("all.mp3")
        pygame.mixer.music.play()
        playing = True
    elif paused == False:
        pygame.mixer.music.pause()
        paused = True
    else:
        pygame.mixer.music.unpause()
        paused = False

egg()