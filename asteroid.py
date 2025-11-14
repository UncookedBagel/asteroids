from constants import *
from circleshape import CircleShape
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self,x, y, radius):
        super().__init__(x, y, radius)
        self.radius = radius
        
    def draw(self, screen):
        pygame.draw.circle(screen,"white",self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            vel_1 = self.velocity.rotate(random.uniform(20,50))
            vel_2 = self.velocity.rotate((random.uniform(20,50)*-1))
            
            rad_1 = self.radius - ASTEROID_MIN_RADIUS
            rad_2 = self.radius - ASTEROID_MIN_RADIUS

            a2 = Asteroid(self.position.x,self.position.y,rad_1)
            a3 = Asteroid(self.position.x,self.position.y,rad_2)

            a2.velocity = vel_1 * 1.2
            a3.velocity = vel_2 * 1.2

