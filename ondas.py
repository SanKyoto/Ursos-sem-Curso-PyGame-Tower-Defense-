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
def proxima_onda ():
    global ondas, quantidade, gerados, contador
    if gerados==quantidade and len(inimigos.zumbis)==0:
        ondas+=1
        quantidade=ondas*2
        gerados=0
        contador=0