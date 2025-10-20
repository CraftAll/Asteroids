from constants import *
from circleshape import CircleShape
import pygame
import random
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def split(self):
        angle_of_split = random.uniform(20,50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        if 0 >= new_radius:
            self.kill()
            return
        first_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        first_asteroid.velocity = self.velocity.rotate(angle_of_split)*1.2
        second_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        second_asteroid.velocity = self.velocity.rotate(-angle_of_split)*1.2
        self.kill()

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    

    def update(self, dt):
        self.position += self.velocity * dt

