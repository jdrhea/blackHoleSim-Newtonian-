import pygame
import math 
import numpy as np

SCREEN_WIDTH = 1920/1.5
SCREEN_HEIGHT = 1080/1.5

pygame.init()
clock = pygame.time.Clock()
window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Black Hole Paczyński-Witta Simulator")


M,G,C=1,1,1
r_to_center_M = 8
playback_speed = 1
PIXELS_PER_M = 40


class BlackHole:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.sw_radius = G*M/C**2
        self.event_horizon = self.sw_radius * 2
        self.r_M = np.array([0,0])
    def display(self, window):
        self.scaled_event_horizon = self.event_horizon * PIXELS_PER_M
        self.blackholeRect = pygame.Rect(self.x,self.y, self.scaled_event_horizon, self.scaled_event_horizon)
        pygame.draw.circle(window, (255,0,0), (self.x, self.y) , self.scaled_event_horizon)
    def update(self, dt):
        print("")
class Object:
    def __init__(self, r_M, color):
        self.color = color
        self.velocity = np.array([0,-0.3])
        self.r_M = np.array([r_M,0])

    def update(self, dt):
        distance = self.r_M - black_hole.r_M
        mag_dist = np.linalg.norm(distance)
        self.unit_dist = distance / mag_dist
        print(object1.unit_dist)
        print(object1.r_M)


        u = mag_dist - 2*M
        phi = -M / u
        ax = phi / u
        self.a = np.array([ax,np.zeros_like(ax)])
        self.a = self.a * self.unit_dist
                          # Paczyński–Wiita: -M/(r-2M)^2

        self.velocity = self.velocity + self.a * dt
        self.r_M = self.r_M + self.velocity * dt

    def display(self, window):
        self.x = black_hole.x + self.r_M[0] * PIXELS_PER_M
        self.y = black_hole.y + self.r_M[1] * PIXELS_PER_M
        self.lightRect = pygame.Rect(self.x,self.y, 6, 6)
        pygame.draw.circle(window, self.color, (self.x, self.y) , 6)


black_hole= BlackHole(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
object1 = Object(4, (0,0,255))
object2 = Object(6, (0,255,0))
object3 = Object(5, (255,0,0))
render = [black_hole, object1, object2, object3]

while True:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    raw_dt = clock.tick(60) / 1000
    dt = playback_speed * raw_dt
    window.fill("black")
    for b in render[:]:
        b.update(dt)
        b.display(window)
    pygame.display.flip()