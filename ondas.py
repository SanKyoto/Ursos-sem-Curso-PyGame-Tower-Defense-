import inimigos

ondas = 1
quantidade = ondas * 2
contador = 0
intervalo = 60
gerados = 0

def gerar_zumbis(caminho):
    global contador, gerados
    contador += 1
    if contador >= intervalo:
        if gerados < quantidade:
            inimigos.criar_zumbi(caminho)
            gerados += 1
        contador = 0