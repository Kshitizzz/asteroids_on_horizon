import random
from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, 
                           self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt


    def split(self):
        # kill the shot asteroid
        self.kill()
        # check if asteroid is already the smallest split
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        # split asteroid
        log_event("asteroid_split")
        # create new smaller asteroids
        asteroid_1 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        asteroid_2 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        # set velocity vectors to new random angles between 20 and 50 degrees
        asteroid_1.velocity = self.velocity.rotate(random.uniform(20, 50)) * 1.2
        asteroid_2.velocity = self.velocity.rotate(random.uniform(20, 50)) * 1.2
        
