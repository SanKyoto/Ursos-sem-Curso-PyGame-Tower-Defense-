import pygame
import torres
import inimigos
raios = []
azul = (100, 200, 255)
laranja = (255, 100, 0)

def calcular_distancia(x1, y1, x2, y2):
    distancia = ((x2 - x1)**2 + (y2 - y1))**0.5
    return distancia