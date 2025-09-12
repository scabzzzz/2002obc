import os, pygame
os.environ["SDL_VIDEODRIVER"] = "kmsdrm"

pygame.init()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
pygame.display.set_caption("Test Screen 8=====D ~ pkew pkew ~~~")

screen.fill((200,100,0))
pygame.display.flip()
pygame.time.wait(3000)
