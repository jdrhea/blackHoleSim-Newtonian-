import pygame
import pygame.gfxdraw
import math 
import numpy as np
import random

SCREEN_WIDTH = 1920/1.5
SCREEN_HEIGHT = 1080/1.5

pygame.init()
clock = pygame.time.Clock()
window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
canvas = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
line_layer = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
pygame.display.set_caption("Black Hole Paczyński-Witta Simulator")


M,G,C=1,1,1
r_to_center_M = 8
DT = 0.1            # size of one physics step, never changes with speed
playback_speed = 17
PIXELS_PER_M = 10


class BlackHole:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.sw_radius = G*M/C**2
        self.event_horizon = self.sw_radius * 2
        self.r_M = np.array([0,0])
    def display(self, window, line_layer):
        self.scaled_event_horizon = self.event_horizon * PIXELS_PER_M
        self.blackholeRect = pygame.Rect(0, 0, self.scaled_event_horizon*2, self.scaled_event_horizon*2)
        self.blackholeRect.center = (self.x, self.y)
        pygame.draw.circle(window, (255,165,0), (self.x, self.y) , 6*M * PIXELS_PER_M)
        pygame.draw.circle(window, (255,0,0), (self.x, self.y) , self.scaled_event_horizon)
    def update(self, dt):
        pass
class Object:
    def __init__(self, r_M, color):
        self.colorx,self.colory,self.colorz = color
        self.r_M = np.array([r_M,0])
        self.i_v = -math.sqrt(M*r_M) / (r_M - 2*M)
        self.velocity = np.array([0,self.i_v/1.1])
        self.positions = []
        self.line_layer = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    def update(self, dt):
        distance = self.r_M - black_hole.r_M
        self.mag_dist = np.linalg.norm(distance)
        self.unit_dist = distance / self.mag_dist

        u = self.mag_dist - 2*M
        phi = -M / u
        self.a = phi / u * self.unit_dist
                          # Paczyński–Wiita: -M/(r-2M)^2
        # print(self.mag_dist, np.linalg.norm(self.velocity), np.linalg.norm(self.a))
        self.velocity = self.velocity + self.a * dt
        self.r_M = self.r_M + self.velocity * dt

    def display(self, window, line_layer):
        self.x = black_hole.x + self.r_M[0] * PIXELS_PER_M
        self.y = black_hole.y + self.r_M[1] * PIXELS_PER_M
        self.lightRect = pygame.Rect(0, 0, 12, 12)
        self.lightRect.center = (self.x, self.y)
        pygame.draw.circle(window, (self.colorx,self.colory,self.colorz), (self.x, self.y) , 6)
        pos = np.array([self.x, self.y])
        if len(self.positions) < 1000:
            self.positions.append(pos)
        else:
            self.positions.remove(self.positions[0])
        self.line_layer.fill((0, 0, 0, 0))
        for i in range(1, len(self.positions)):
            pos1 = self.positions[i-1]
            pos2 = self.positions[i]

            pos1x = pos1[0]
            pos1y = pos1[1]

            pos2x = pos2[0]
            pos2y = pos2[1]
            # alpha = max(0, min(int(-math.pow(1.2, i - 10))+255, 255))
            alpha = 255

            pygame.gfxdraw.line(self.line_layer,int(pos1x),int(pos1y),int(pos2x),int(pos2y),(int(self.colorx), int(self.colory), int(self.colorz), alpha))
        window.blit(self.line_layer, (0, 0))



black_hole= BlackHole(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
object1 = Object(17, (0,0,255))
object2 = Object(15, (0,255,0))
object3 = Object(20, (255,0,0))
more_objects = [Object(random.randint(3,20), (random.randint(0,255),random.randint(0,255),random.randint(0,255))) for _ in range(random.randint(25,50))]
reg_objects = [black_hole, object1, object2, object3]
render = reg_objects




while True:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    clock.tick(60)
    canvas.fill((0, 0, 0))
    for b in render[:]:
        for _ in range(playback_speed):
            b.update(DT)
        b.display(canvas, line_layer)
        if b is not black_hole and b.lightRect.colliderect(black_hole.blackholeRect):
            render.remove(b)
    window.blit(canvas, (0, 0))
    pygame.display.flip()