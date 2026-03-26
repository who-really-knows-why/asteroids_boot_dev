import random
from logger import log_event
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        
    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event(f"asteroid_split")
        new_angle = random.uniform(20,50)
        new_vector1 = pygame.Vector2.rotate(self.velocity, new_angle) * 1.2
        new_vector2 = pygame.Vector2.rotate(self.velocity, -new_angle) * 1.2

        new_radius= self.radius - ASTEROID_MIN_RADIUS

        first_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        second_asteroid = Asteroid(self.position.x, self.position.y, new_radius)

        first_asteroid.velocity = new_vector1
        second_asteroid.velocity = new_vector2
