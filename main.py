import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, ASTEROID_KINDS, ASTEROID_MIN_RADIUS
from constants import ASTEROID_MAX_RADIUS, ASTEROID_SPAWN_RATE_SECONDS
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
dt = 0
# creating player groups 
updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()
Player.containers = (updatable, drawable)
# asteroids group
asteroids = pygame.sprite.Group()
# create new player at the center of the screen
player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
# create new steroid
Asteroid.containers = (asteroids, updatable, drawable)
# asteroidfield group
AsteroidField.containers = (updatable)
asteroidfield = AsteroidField()

while True:
    log_state()
    # get user events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    # update player position
    updatable.update(dt)
    # draw frame
    screen.fill((0, 0, 0))
    for to_draw in drawable:
        to_draw.draw(screen)
    # show frame
    pygame.display.flip()
    # compute frame length
    delta = clock.tick(60)
    dt = delta / 1000.0
    


if __name__ == "__main__":
    main()
