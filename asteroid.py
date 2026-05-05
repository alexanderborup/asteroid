import pygame   
from circleshape import CircleShape
from constants import LINE_WIDTH,ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        velocity1 = self.velocity.rotate(angle)
        velocity2 = self.velocity.rotate(-angle)
        as11 = Asteroid(self.position.x, self.position.y, self.radius-ASTEROID_MIN_RADIUS)
        as12 = Asteroid(self.position.x, self.position.y, self.radius-ASTEROID_MIN_RADIUS)
        as11.velocity += velocity1 * 1.2    
        as12.velocity += velocity2 * 1.2    
        #as11 *= 1.2
        #as12.velocity = as2 * 1.2
        
 