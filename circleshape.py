import pygame
from typing import Optional, Any

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    position: pygame.Vector2
    containers: tuple[pygame.sprite.Group, ...] | None = None
    def __init__(self, x: float, y: float, radius: int, velocity: pygame.Vector2 | None = None):
        # we will be using this later
        if self.containers is not None:
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.radius = radius
        
        if velocity is None:
            self.velocity = pygame.Vector2(0, 0)
        else:
            self.velocity = velocity
        

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other: "CircleShape"):
        distance = self.position.distance_to(other.position)
        return distance <= self.radius + other.radius