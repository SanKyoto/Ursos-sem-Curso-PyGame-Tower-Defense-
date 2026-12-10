import inimigos

ondas = 1
quantidade = ondas * 2
contador = 0
intervalo = 60
gerados = 0
maximo_ondas = 10
finalizado = False
modo_infinito = False

def gerar_magos(caminho):
    global contador, gerados
    contador += 1
    if contador >= intervalo:
        if gerados < quantidade:
            inimigos.criar_magos(caminho)
            gerados += 1
        contador = 0
def proxima_onda():
    global ondas, quantidade, gerados, contador, finalizado
    if gerados == quantidade and len(inimigos.magos) == 0:
        if ondas == maximo_ondas and modo_infinito == False:
            finalizado = True
        else:
            ondas += 1
            quantidade = ondas * 2
            gerados = 0
            contador = 0
def continuar_jogo():
    global modo_infinito, finalizado
    modo_infinito = True
    finalizado = False
    proxima_onda()
def reiniciar_ondas():
    global ondas, quantidade, contador, gerados, finalizado, modo_infinito
    ondas = 1
    quantidade = ondas * 2
    contador = 0
    gerados = 0
    finalizado = False
    modo_infinito = False

def reiniciar_ondas():
    global ondas, quantidade, contador, gerados, finalizado, modo_infinito
    ondas = 1
    quantidade = ondas * 2
    contador = 0
    gerados = 0
    finalizado = False
    modo_infinito = False