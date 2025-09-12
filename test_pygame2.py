import os, pygame
os.environ["SDL_FBDEV"] = "/dev/fb0"
os.environ["SDL_VIDEODRIVER"] = "fbcon"

pygame.init()
screen = pygame.display.set_mode((800,480), pygame.FULLSCREEN)
screen.fill((200,100,0))
pygame.display.flip()
pygame.time.wait(3000)
