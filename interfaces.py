import pygame
import ondas
import jogador

preto = (0, 0, 0)
vermelho = (220, 60, 60)
verde = (0, 148, 64)

def desenhar_ondas(tela, fonte):
    texto = fonte.render(f"Ondas: {ondas.ondas}", True, preto)
    tela.blit(texto, (20, 20))

def desenhar_vidas(tela, fonte):
    texto = fonte.render(f"Vidas: {jogador.vidas}", True, vermelho)
    tela.blit(texto, (20, 60))

def desenhar_dinheiro(tela, fonte):
    texto = fonte.render(f"Dinheiro: {jogador.dinheiro}", True, verde)
    tela.blit(texto, (20, 100))