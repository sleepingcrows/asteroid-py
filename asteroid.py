import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event, log_state

class Asteroid(CircleShape):
    def __init_(self, x, y, radius):
        super().__init__(x,y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return
        else:
            self.kill()
            log_event("asteroid_split")
            rand1 = random.uniform(20, 50)
            rand2 = random.uniform(20, 50)
            vel1 = self.velocity.rotate(random.randint(-30,30))
            vel2 = self.velocity.rotate(random.randint(-30,30))
            newrad = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x,self.position.y, newrad)
            asteroid1.velocity = vel1 * 1.2
            asteroid2 = Asteroid(self.position.x,self.position.y, newrad)
            asteroid2.velocity = vel2 * 1.2
            return

