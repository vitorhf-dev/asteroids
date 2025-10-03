import pygame
from circleshape import CircleShape  # or a tiny custom base
import random

class Particle(pygame.sprite.Sprite):
    def __init__(self, x, y, vel, color=(255,255,255), lifetime=0.4, size=2):
        super().__init__(self.containers)
        self.pos = pygame.Vector2(x, y)
        self.vel = pygame.Vector2(vel)
        self.color = color
        self.life = lifetime
        self.size = size

    def update(self, dt):
        self.life -= dt
        if self.life <= 0:
            self.kill()
            return
        self.pos += self.vel * dt
        # slight drag
        self.vel *= 0.98

    def draw(self, screen):
        alpha = max(0, min(255, int(255 * (self.life / 0.4))))
        color = (*self.color[:3],)
        pygame.draw.circle(screen, color, (int(self.pos.x), int(self.pos.y)), self.size)