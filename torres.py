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