import pygame
import math 

SCREEN_WIDTH = 1920/1.5
SCREEN_HEIGHT = 1080/1.5

pygame.init()
clock = pygame.time.Clock()
window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


M=1
G=6.674e-11
c= 2.998e8
r_to_center_M = 8


class BlackHole:
    def __init__(self,x,y, mass):
        self.x = x
        self.y = y
        self.mass = mass
        self.sw_radius = G*self.mass/c**2
        self.evemt_horizon = self.sw_radius * 2
    def display(self, window):
        self.screen_radius = math.log(self.evemt_horizon)
        self.blackholeRect = pygame.Rect(self.x,self.y, self.screen_radius, self.screen_radius)
        pygame.draw.circle(window, (255,0,0), (self.x, self.y) , self.screen_radius)
    def update(self, dt):
        print("")
class Object:
    def __init__(self, r_M, mass_bh, r_bh, color):
        self.r_M = r_M * M
        self.x_raw = r_M * mass_bh*G/c**2
        self.x_convert = self.x_raw / 1e7 / 1.5 + r_bh
        self.y = SCREEN_HEIGHT/2
        self.color = color
        self.distance_to_center = mass_bh
    def update(self, dt):
        def potential(r_to_center_M):
            u = r_to_center_M-2*M
            phi_potential = -M/u
            return phi_potential, u
        def acceleration(phi_potential, u):
            acceleration = 1/u * phi_potential
            return acceleration
        phi_potential, r_to_center= potential(self.r_M)
        print(phi_potential, acceleration(phi_potential, r_to_center))
    def display(self, window):
        self.lightRect = pygame.Rect(self.x_convert,self.y, 6, 6)
        pygame.draw.circle(window, self.color, (self.x_convert, self.y) , 6)


black_hole= BlackHole(SCREEN_WIDTH/2, SCREEN_HEIGHT/2, 10e35)
object1 = Object(3,black_hole.mass,black_hole.x , (0,0,255))
object2 = Object(6,black_hole.mass, black_hole.x, (0,255,0))
object3 = Object(2.1,black_hole.mass, black_hole.x, (0,255,0))
render = [black_hole, object1, object2, object3]

while True:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    dt = clock.tick(60) / 1000
    for b in render[:]:
        b.display(window)
        b.update(dt)
    pygame.display.flip()