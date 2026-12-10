import pygame
import ondas
import jogador
import torres 
import biblioteca as lib

branco = (245, 245, 245)
preto = (0, 0, 0)
vermelho = (220, 60, 60)
verde = (0, 148, 64)
cinza_escuro = (35, 35, 35)
amarelo = (245, 210, 80)

def desenhar_ondas(tela, fonte):
    if ondas.modo_infinito == True:
        mensagem = f"Onda: {ondas.ondas} - Infinito"
    else:
        mensagem = f"Onda: {ondas.ondas}/{ondas.maximo_ondas}"
    texto = fonte.render(mensagem, True, branco)
    tela.blit(texto, (20, 20))
    
def desenhar_vidas(tela, fonte):
    texto = fonte.render(f"Vidas: {jogador.vidas}", True, vermelho)
    tela.blit(texto, (20, 60))

def desenhar_dinheiro(tela, fonte):
    texto = fonte.render(f"Dinheiro: {jogador.dinheiro}", True, verde)
    tela.blit(texto, (20, 100))
    
def desenhar_selecao(tela, fonte):
    if torres.selecionada == "gelo":
        nome = "Mago de Gelo - 100"
    else:
        nome = "Mago de Fogo - 150"
    texto = fonte.render(nome, True, preto)
    tela.blit(texto, (900, 20))
    texto = fonte.render("1 - Gelo | 2 - Fogo", True, preto)
    tela.blit(texto, (900, 60))

def desenhar_atributos(tela, fonte):
    if torres.torre_selecionada != None:
        i = torres.torre_selecionada
        textos = [
            f"Mago de {i['tipo']}",
            f"Nivel: {i['nivel']}",
            f"Dano: {i['dano']}",
            f"Alcance: {i['alcance']}",
            f"Intervalo: {i['intervalo']}"
        ]
        if i["nivel"] < 5:
            textos.append(f"M - Melhorar: {torres.preco_melhoria(i)}")
        else:
            textos.append("Nivel maximo")
        textos.append(f"V - Vender: {i['valor'] // 2}")
        textos.append("ESC - Desmarcar")
        pygame.draw.rect(tela, branco, (980, 95, 290, 230))
        y = 105
        for i in textos:
            texto = fonte.render(i, True, preto)
            tela.blit(texto, (990, y))
            y += 27

def desenhar_resultado(tela, fonte, fonte_titulo, estado):
    tela.fill(cinza_escuro)
    if estado == "vitoria":
        titulo = "VITORIA!"
        cor = verde
        mensagens = [
            "Voce completou todas as ondas!",
            "C - Continuar jogando",
            "R - Reiniciar partida",
            "ENTER - Menu principal"
        ]
    else:
        titulo = "DERROTA!"
        cor = vermelho
        mensagens = [
            "Suas vidas acabaram!",
            f"Onda alcancada: {ondas.ondas}",
            "R - Reiniciar partida",
            "ENTER - Menu principal"
        ]
    texto = fonte_titulo.render(titulo, True, cor)
    centro_x = lib.Largura // 2
    x = centro_x - texto.get_width() // 2
    tela.blit(texto, (x, 200))
    y = 320
    for i in mensagens:
        texto = fonte.render(i, True, branco)
        x = centro_x - texto.get_width() // 2
        tela.blit(texto, (x, y))
        y += 60
def desenhar_menu(tela, fonte, fonte_titulo, fundo):
    tela.blit(fundo, (0, 0))
    largura = 700
    altura = 480
    x = (lib.Largura - largura) // 2
    y = (lib.Altura - altura) // 2
    pygame.draw.rect(tela, cinza_escuro, (x, y, largura, altura), border_radius=15)
    textos = [
        fonte_titulo.render("TOWER DEFENSE", True, branco),
        fonte.render("ENTER - Jogar", True, verde),
        fonte.render("ESC - Sair", True, vermelho)
    ]
    centro_x = lib.Largura // 2
    y = 180
    for i in textos:
        x = centro_x - i.get_width() // 2
        tela.blit(i, (x, y))
        y += 90
def desenhar_paineis(tela):
    pygame.draw.rect(tela, cinza_escuro, (10, 10, 330, 130), border_radius=10)
    pygame.draw.rect(tela, cinza_escuro, (890, 10, 380, 90), border_radius=10)