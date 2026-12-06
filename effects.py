import random
import cv2

class ParticleSystem:
    def __init__(self):
        self.particles = []

    def add(self, x, y, color):
        for _ in range(6):
            self.particles.append([
                x, y,
                random.uniform(-3,3),
                random.uniform(-3,3),
                color,
                random.randint(6,12)
            ])

    def update(self, frame):
        new_particles = []

        for p in self.particles:
            x,y,vx,vy,color,life = p

            x += int(vx)
            y += int(vy)
            life -= 1

            if life > 0:
                cv2.circle(frame, (x,y), 2, color, -1)
                new_particles.append([x,y,vx,vy,color,life])

        self.particles = new_particles