import pygame
from constants import *
from circleshape import *
from player import *

def main():
    pygame.init()

    print("Starting Asteroids!")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Clock = pygame.time.Clock()
    dt = 0
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen, pygame.Color(0, 0, 0, 255))
        player.draw(screen)
        pygame.display.flip()
        Clock.tick(60)
        dt = Clock.get_time()/1000


if __name__ == "__main__":
    main()
