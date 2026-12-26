from circleshape import CircleShape
import constants
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position,self.radius, constants.LINE_WIDTH)
    def update(self, dt):
        self.position+= self.velocity *dt
    def split(self):
        self.kill()
        if self.radius > constants.ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            velocity = self.velocity.rotate(angle)
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            a = Asteroid(self.position.x, self.position.y, new_radius)
            a.velocity = velocity *1.2
            b = Asteroid(self.position.x, self.position.y, new_radius)
            b.velocity = velocity* -1.2

