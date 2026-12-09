#Variáveis
zumbis = []
ondas = 1
quantidade = ondas * 2
contador = 0
intervalo = 60
gerados = 0
velocidade = 2
#Funções
def criar_zumbi(caminho):
    zumbi = {
        "x": caminho[0][0],
        "y": caminho[0][1],
        "destino": 1,
        "velocidade": velocidade
    }
    zumbis.append(zumbi)

def movimentar_zumbi(x, y, destino, caminho, velocidade):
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
        if destino == len(caminho):
            destino = 1
            x = caminho[0][0]
            y = caminho[0][1]
    return x, y, destino

def gerar_zumbis(caminho):
    global contador, gerados
    contador += 1
    if contador >= intervalo:
        if gerados < quantidade:
            criar_zumbi(caminho)
            gerados += 1
        contador = 0

def movimentar_zumbis(caminho):
    for z in zumbis:
        z["x"], z["y"], z["destino"] = movimentar_zumbi(z["x"], z["y"], z["destino"], caminho, z["velocidade"])

def desenhar_zumbis(tela, imagem):
    for z in zumbis:
        tela.blit(imagem, (z["x"] - 25, z["y"] - 25))