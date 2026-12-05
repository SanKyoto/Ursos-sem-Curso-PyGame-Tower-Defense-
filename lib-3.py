import pygame
import math
# função para a configuração das torres
TIPOS_TORRE = {
    "basica": {
        "preco": 50,
        "dano": 10,
        "alcance": 120,
        "intervalo": 700,
        "cor": (50, 150, 255)
    },

    "avancada": {
        "preco": 100,
        "dano": 25,
        "alcance": 180,
        "intervalo": 1000,
        "cor": (255, 100, 50)
    }
}