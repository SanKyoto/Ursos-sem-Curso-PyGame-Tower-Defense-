import pygame
import ondas
import jogador
import torres 

branco = (245, 245, 245)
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
    tela.blit(texto, (900, 20))
    texto = fonte.render("1 - Gelo | 2 - Fogo", True, preto)
    tela.blit(texto, (900, 60))

def desenhar_atributos(tela, fonte):
    if torres.torre_selecionada != None:
        i = torres.torre_selecionada
        textos = [
            f"Mago de {i['tipo']}",
            f"Nivel: {i['nivel']}",
            f"Dano: {i['dano']}",
            f"Alcance: {i['alcance']}",
            f"Intervalo: {i['intervalo']}"
        ]
        if i["nivel"] < 5:
            textos.append(f"M - Melhorar: {torres.preco_melhoria(i)}")
        else:
            textos.append("Nivel maximo")
        textos.append(f"V - Vender: {i['valor'] // 2}")
        textos.append("ESC - Desmarcar")
        pygame.draw.rect(tela, branco, (980, 95, 290, 230))
        y = 105
        for i in textos:
            texto = fonte.render(i, True, preto)
            tela.blit(texto, (990, y))
            y += 27