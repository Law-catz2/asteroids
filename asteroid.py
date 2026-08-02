from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
from circleshape import CircleShape
import pygame
import random


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return 
        else:
            log_event("asteroid_split")
            rotation = random.uniform(20, 50)
            first = self.velocity.rotate(rotation)
            second = self.velocity.rotate(-rotation)

            split_radius = self.radius - ASTEROID_MIN_RADIUS

            asteroid_split1 = Asteroid(self.position.x, self.position.y, split_radius)
            asteroid_split2 = Asteroid(self.position.x, self.position.y, split_radius)

            asteroid_split1.velocity = first * 1.2
            asteroid_split2.velocity = second * 1.2


