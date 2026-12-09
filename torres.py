import jogador
import biblioteca as lib

torres = []
selecionada = "fogo"
tamanho = 80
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
    for i in range (len(caminho) - 1):
        x1, y1 = caminho[i]
        x2, y2 = caminho [i + 1]
        esquerda = min (x1, x2 - 75)
        direita = max (y1, y2) + 75
        baixo = max (y1, y2) + 75
        if esquerda <= x <= direita and baixo <= y <= baixo:
            return True
    return False
def verificar_torres(x, y):
    for i in torres:
        if abs(x - i["x"]) < tamanho and abs(y - i["y"]) < tamanho:
            return False
    return True