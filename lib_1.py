Largura = 1280
Altura = 720

caminho = [(0, 250), (300, 250), (300, 500), (650, 500), (650, 200), (950, 200), (950, 450), (1280, 450)]
gelo = (165, 215, 235)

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
