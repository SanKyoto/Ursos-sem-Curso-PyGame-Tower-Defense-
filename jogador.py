vidas=20
dinheiro=500
def perder_vida():
    global vidas
    if vidas > 0:
        vidas -= 1
def ganhar_dinheiro(valor):
    global dinheiro 
    dinheiro += valor
def gastar_dinheiro(valor):
    global dinheiro
    dinheiro -= valor
def reiniciar_jogador():
    global vidas, dinheiro
    vidas = 20
    dinheiro = 500