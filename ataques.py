import pygame
import torres
import inimigos
raios = []
azul = (100, 200, 255)
laranja = (255, 100, 0)

def calcular_distancia(x1, y1, x2, y2):
    diferenca_x = x2 - x1
    diferenca_y = y2 - y1
    distancia = (diferenca_x**2 + diferenca_y**2)**0.5
    return distancia
def encontrar_inimigo(torre):
    for i in inimigos.magos:
        distancia = calcular_distancia(torre["x"], torre["y"], i["x"], i["y"])
        if distancia <= torre["alcance"]:
            return i
    return None
def criar_raio(torre, inimigo):
    raio = {
        "x": torre["x"],
        "y": torre["y"],
        "alvo": inimigo,
        "tipo": torre["tipo"],
        "dano": torre["dano"],
        "duracao": 15
    }
    raios.append(raio)

    inimigos.receber_dano(inimigo, torre["dano"])

def atacar():
    for i in torres.torres:
        i["contador"] += 1
        if i["contador"] >= i["intervalo"]:
            inimigo = encontrar_inimigo(i)
            if inimigo != None:
                criar_raio(i, inimigo)
                i["contador"] = 0
def atualizar_raios():
    for i in raios.copy():
        i["duracao"] -= 1
        if i["duracao"] <= 0 or i["alvo"] not in inimigos.magos:
            raios.remove(i)
def desenhar_raios(tela):
    for i in raios:
        if i["tipo"] == "gelo":
            cor = azul
        else:
            cor = laranja
        alvo = i["alvo"]
        pygame.draw.line(tela, cor, (i["x"], i["y"]), (alvo["x"], alvo["y"]), 5)

def reiniciar_ataques():
    raios.clear()