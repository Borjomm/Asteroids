import pygame
from typing import Optional, Any

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...] | None = None
    def __init__(self, x: float, y: float, radius: int):
        # we will be using this later
        if self.containers is not None:
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other: "CircleShape"):
        distance = self.position.distance_to(other.position)
        return distance <= self.radius + other.radius