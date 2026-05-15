import sys
import pygame
from pygame.locals import *
from const import *
from game import Game


def main():
    pygame.init()
    #generate the windows
    windows = pygame.display.set_mode( WINDOW_SIZE )
    game = Game(windows)
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                game.mouseClickHandler(event.button)
        windows.fill((255, 255, 255))
        game.update()
        game.generate()
        pygame.display.update()


if __name__ == '__main__':
    main()