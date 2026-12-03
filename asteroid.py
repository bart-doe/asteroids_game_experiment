import random
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x,y,radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        pass
    
    def update(self, dt):
        self.position += self.velocity * dt
        pass
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_degree = random.uniform(20,50)

        asteroid1_drift = self.velocity.rotate(random_degree)
        asteroid2_drift = self.velocity.rotate(-random_degree)

        new_asteroid_size = self.radius - ASTEROID_MIN_RADIUS

        first_fragment = Asteroid(self.position.x, self.position.y, new_asteroid_size)
        second_fragment = Asteroid(self.position.x, self.position.y, new_asteroid_size)

        first_fragment.velocity = asteroid1_drift * 1.2
        second_fragment.velocity = asteroid2_drift * 1.2
        pass
