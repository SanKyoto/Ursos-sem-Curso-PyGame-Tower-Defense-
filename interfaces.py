import pygame
import ondas
preto = (0, 0, 0)

def desenhar_ondas(tela, fonte):
    texto = fonte.render(f"Ondas: {ondas.ondas}", True, preto)
    tela.blit(texto, (20, 20))
    