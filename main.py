import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
dt = 0
# creating empty groups 
updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()
Player.containers = (updatable, drawable)
# create new player at the center of the screen
player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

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
