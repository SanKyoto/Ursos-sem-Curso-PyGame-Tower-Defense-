import jogador
import pygame
#Variáveis
magos = []
velocidade = 2
vermelho = (200, 0, 0)
verde = (0, 200, 0)
#Funções
def criar_magos(caminho):
    mago = {
        "x": caminho[0][0],
        "y": caminho[0][1],
        "destino": 1,
        "velocidade": velocidade,
        "vida": 75,
        "vida_maxima": 75
    }
    magos.append(mago)

def movimentar_mago(x, y, destino, caminho, velocidade):
    alvo_x = caminho[destino][0]
    alvo_y = caminho[destino][1]
    if x < alvo_x:
        x = min(x + velocidade, alvo_x)
    elif x > alvo_x:
        x = max(x - velocidade, alvo_x)
    elif y < alvo_y:
        y = min(y + velocidade, alvo_y)
    elif y > alvo_y:
        y = max(y - velocidade, alvo_y)
    if x == alvo_x and y == alvo_y:
        destino += 1
    return x, y, destino

def movimentar_magos(caminho):
    for z in magos.copy():
        z["x"], z["y"], z["destino"] = movimentar_mago(z["x"], z["y"], z["destino"], caminho, z["velocidade"])
        if z["destino"] == len(caminho):
            magos.remove(z)
            jogador.perder_vida()
def desenhar_magos(tela, imagem):
    for z in magos:
        tela.blit(imagem, (z["x"] - 40, z["y"] - 40))
        desenhar_barra_vida(tela, z)
def receber_dano(inimigo, dano):
    inimigo["vida"] -= dano
    if inimigo["vida"] <= 0:
        magos.remove(inimigo)
        jogador.ganhar_dinheiro(25)
def desenhar_barra_vida(tela, inimigo):
    x = inimigo["x"] - 25
    y = inimigo["y"] - 45
    largura = 50
    altura = 6
    proporcao = inimigo["vida"] / inimigo["vida_maxima"]
    pygame.draw.rect(tela, vermelho, (x, y, largura, altura))
    pygame.draw.rect(tela, verde, (x, y, int(largura * proporcao), altura))
def reiniciar_inimigos():
    magos.clear()