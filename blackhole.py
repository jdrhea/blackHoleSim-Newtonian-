import pygame
M=1
r_to_center_M = 8

def potential(r_to_center_M):
    u = r_to_center_M-2*M
    phi_potential = -M/u
    return phi_potential, u
def acceleration(phi_potential, u):
    acceleration = 1/u * phi_potential
    return acceleration
x,y= potential(r_to_center_M)
print(x, acceleration(x, y))