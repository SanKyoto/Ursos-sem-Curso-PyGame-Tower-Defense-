import pygame
import torres
import inimigos
raios = []
azul = (100, 200, 255)
laranja = (255, 100, 0)

def calcular_distancia(x1, y1, x2, y2):
    distancia = ((x2 - x1)**2 + (y2 - y1))**0.5
    return distancia
def encontrar_inimigo(torre):
    for i in inimigos.mago:
        distancia = calcular_distancia(torre["x"], torre["y"], i["x"], i["y"])
        if distancia <= torre["alcance"]:
            return i
    return None