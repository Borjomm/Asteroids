import pygame
import sys
from pygame.sprite import Group

from logger import log_state, log_event
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, FPS
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    asteroids = Group()
    updatable = Group()
    drawable = Group()
    shots = Group()

    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)


    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()

    while True:

        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        for thing in updatable:
            thing.update(dt)
        for thing in asteroids:
            if thing.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit(0)
            for shot in shots:
                if thing.collides_with(shot):
                    log_event("asteroid_shot")
                    thing.split()
                    shot.kill()
        for thing in drawable:
            thing.draw(screen)

        

        dt = clock.tick(FPS) / 1000
        pygame.display.flip()


if __name__ == "__main__":
    main()