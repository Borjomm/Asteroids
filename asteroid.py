import pygame
import random

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_COLOR, ASTEROID_MIN_RADIUS, ASTEROID_SPLIT_VELOCITY_MULTIPLIER
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: int, velocity: pygame.Vector2 | None = None):
        super().__init__(x,y,radius, velocity)
        

    def draw(self, screen):
        pygame.draw.circle(screen, ASTEROID_COLOR, self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        radius = self.radius - ASTEROID_MIN_RADIUS
        vel_a = self.velocity.rotate(-angle) * ASTEROID_SPLIT_VELOCITY_MULTIPLIER
        vel_b = self.velocity.rotate(angle) * ASTEROID_SPLIT_VELOCITY_MULTIPLIER
        Asteroid(self.position.x, self.position.y, radius, vel_a)
        Asteroid(self.position.x, self.position.y, radius, vel_b)


