import pygame
import ondas
import jogador
import torres 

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
def desenhar_selecao(tela, fonte):
    if torres.selecionada == "gelo":
        nome = "Mago de Gelo - 100"
    else:
        nome = "Mago de Fogo - 150"
    texto = fonte.render(nome, True, preto)
    tela.blint(texto, (900, 20))
    texto = fonte.render("1 - Gelo | 2 - Fogo", True, preto)
    tela.blint(texto, (900, 60))