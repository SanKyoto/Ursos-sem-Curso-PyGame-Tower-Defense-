import jogador
import biblioteca as lib
import pygame

branco = (255, 255, 255)
torres = []
verde = (0, 200, 0)
vermelho = (220, 0, 0)
selecionada = "fogo"
tamanho = 80
torre_selecionada = None
tipos = {
    "fogo": {
        "preco": 150,
        "dano": 25,
        "alcance": 120,
        "intervalo": 90,
    },

    "gelo": {
        "preco": 100,
        "dano": 10,
        "alcance": 150,
        "intervalo": 60,
    }
}

def selecionar_torre(tipo):
    global selecionada
    selecionada = tipo

def verificar_caminho(x, y, caminho):
    for i in range(len(caminho) - 1):
        x1, y1 = caminho[i]
        x2, y2 = caminho[i + 1]
        esquerda = min(x1, x2) - 75
        direita = max(x1, x2) + 75
        cima = min(y1, y2) - 75
        baixo = max(y1, y2) + 75
        if esquerda <= x <= direita and cima <= y <= baixo:
            return False
    return True

def verificar_torres(x, y):
    for t in torres:
        if abs(x - t["x"]) < tamanho and abs(y - t["y"]) < tamanho:
            return False
    return True

def verificar_limites(x, y):
    if x < 40 or x > lib.Largura - 40:
        return False
    if y < 40 or y > lib.Altura - 40:
        return False
    return True

def verificar_posicao(x, y, caminho):
    tipo = tipos[selecionada]
    if jogador.dinheiro < tipo["preco"]:
        return False
    if not verificar_caminho(x, y, caminho):
        return False
    if not verificar_torres(x, y):
        return False
    if not verificar_limites(x, y):
        return False
    if x < 380 and y < 180:
        return False
    if x > 850 and y < 140:
        return False
    return True

def criar_torre(x, y, caminho):
    tipo = tipos[selecionada]
    if not verificar_posicao(x, y, caminho):
        return
    torre = {
        "x": x,
        "y": y,
        "tipo": selecionada,
        "dano": tipo["dano"],
        "alcance": tipo["alcance"],
        "intervalo": tipo["intervalo"],
        "contador": 0,
        "nivel": 1,
        "valor": tipo["preco"]
    }
    torres.append(torre)
    jogador.gastar_dinheiro(tipo["preco"])
    
def desenhar_torres(tela, imagens):
    for i in torres:
        imagem = imagens[i["tipo"]]
        tela.blit(imagem, (i["x"] - 40, i["y"] - 40))
        
def selecionar_torre_mapa(x, y):
    global torre_selecionada
    torre_selecionada = None
    for i in torres:
        if abs(x - i["x"]) <= 40 and abs(y - i["y"]) <= 40:
            torre_selecionada = i
            return

def desmarcar_torre():
    global torre_selecionada
    torre_selecionada = None
    
def preco_melhoria(torre):
    return torre["nivel"] * 75

def melhorar_torre():
    if torre_selecionada == None:
        return
    i = torre_selecionada
    if i["nivel"] >= 5:
        return
    preco = preco_melhoria(i)
    if jogador.dinheiro < preco:
        return
    jogador.gastar_dinheiro(preco)
    i["nivel"] += 1
    i["dano"] += 5
    i["alcance"] += 15
    i["intervalo"] -= 5
    i["valor"] += preco
    
def vender_torre():
    global torre_selecionada
    if torre_selecionada == None:
        return
    valor = torre_selecionada["valor"] // 2
    jogador.ganhar_dinheiro(valor)
    torres.remove(torre_selecionada)
    torre_selecionada = None

def desenhar_alcance(tela):
    if torre_selecionada != None:
        i = torre_selecionada
        pygame.draw.circle(tela, branco, (i["x"], i["y"]), i["alcance"], 2)

def reiniciar_torres():
    global selecionada, torre_selecionada
    torres.clear()
    selecionada = "fogo"
    torre_selecionada = None
def desenhar_previa(tela, imagens, caminho):
    x, y = pygame.mouse.get_pos()
    tipo = tipos[selecionada]
    if verificar_posicao(x, y, caminho):
        cor = verde
    else:
        cor = vermelho
    pygame.draw.circle(tela, cor, (x, y), tipo["alcance"], 2)
    imagem = imagens[selecionada].copy()
    imagem.set_alpha(130)
    tela.blit(imagem, (x - 40, y - 40))