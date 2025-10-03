# python
import pygame
from circleshape import CircleShape

class NukePickup(CircleShape):
    def __init__(self, x, y, radius=8):
        super().__init__(x, y, radius)
        self.pulse = 0.0

    def update(self, dt):
        self.pulse = (self.pulse + dt) % 1.0  # simple pulsing

    def draw(self, screen):
        alpha = 155 + int(100 * abs(0.5 - self.pulse) * 2)
        color = (255, 255, 0)  # yellow
        pygame.draw.circle(screen, color, (int(self.position.x), int(self.position.y)), self.radius, 2)