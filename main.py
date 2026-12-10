import pygame
import interfaces
import biblioteca as lib
import inimigos
import ondas
import jogador
import torres
import ataques
import historico 
nome_jogador = input("Digite seu nome: ").strip()
if nome_jogador == "":
    nome_jogador = "Jogador"
pygame.init()
tela = pygame.display.set_mode((lib.Largura, lib.Altura))
pygame.display.set_caption("Tower Defense")
relogio = pygame.time.Clock()
mapa = pygame.image.load("Ursos-sem-Curso-PyGame-Tower-Defense-\img\mapa.png")
mapa = pygame.transform.scale(mapa, (lib.Largura, lib.Altura))
fundo_menu = pygame.image.load("Ursos-sem-Curso-PyGame-Tower-Defense-\img\menu.webp")
fundo_menu = pygame.transform.scale(fundo_menu, (lib.Largura, lib.Altura))
mago = pygame.image.load("Ursos-sem-Curso-PyGame-Tower-Defense-\img\inimigo_preto.png").convert_alpha()
mago = pygame.transform.scale(mago, (80, 80))
mago_de_gelo = pygame.image.load("Ursos-sem-Curso-PyGame-Tower-Defense-\img\mago_de_gelo.png").convert_alpha()
mago_de_gelo = pygame.transform.scale(mago_de_gelo, (80, 80))
mago_de_fogo = pygame.image.load("Ursos-sem-Curso-PyGame-Tower-Defense-\img\mago_de_fogo.png").convert_alpha()
mago_de_fogo = pygame.transform.scale(mago_de_fogo, (80, 80))
imagens_torres = {
    "gelo": mago_de_gelo,
    "fogo": mago_de_fogo
}
estado = "menu"
fonte = pygame.font.SysFont("Arial", 30)
fonte_atributos = pygame.font.SysFont("Arial", 22)
fonte_titulo = pygame.font.SysFont("Arial", 70)

def reiniciar_jogo():
    jogador.reiniciar_jogador()
    ondas.reiniciar_ondas()
    inimigos.reiniciar_inimigos()
    torres.reiniciar_torres()
    ataques.reiniciar_ataques()
    
rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.KEYDOWN and estado == "jogando":
            if evento.key == pygame.K_1:
                torres.selecionar_torre("gelo")
            elif evento.key == pygame.K_2:
                torres.selecionar_torre("fogo")
            elif evento.key == pygame.K_m:
                torres.melhorar_torre()
            elif evento.key == pygame.K_v:
                torres.vender_torre()
            elif evento.key == pygame.K_ESCAPE:
                torres.desmarcar_torre()
        if evento.type == pygame.MOUSEBUTTONDOWN and estado == "jogando":
            x, y = evento.pos
            if evento.button == 1 and torres.torre_selecionada == None:
                torres.criar_torre(x, y, lib.caminho)
            elif evento.button == 3:
                torres.selecionar_torre_mapa(x, y)
        if evento.type == pygame.KEYDOWN and estado == "menu":
            if evento.key == pygame.K_RETURN:
                reiniciar_jogo()
                estado = "jogando"
            elif evento.key == pygame.K_ESCAPE:
                rodando = False
        elif evento.type == pygame.KEYDOWN and estado in ["vitoria", "derrota"]:
            if evento.key == pygame.K_RETURN:
                estado = "menu"
            elif evento.key == pygame.K_r:
                reiniciar_jogo()
                estado = "jogando"
            elif evento.key == pygame.K_c and estado == "vitoria":
                ondas.continuar_jogo()
                estado = "jogando"
        if evento.type == pygame.QUIT:
            rodando = False
    if estado == "jogando":
        ondas.gerar_magos(lib.caminho)
        inimigos.movimentar_magos(lib.caminho)
        ataques.atacar()
        ataques.atualizar_raios()
        ondas.proxima_onda()
        if jogador.vidas <= 0:
            estado = "derrota"
            historico.salvar_partida(nome_jogador, ondas.ondas, jogador.vidas, jogador.dinheiro, estado, ondas.modo_infinito)
        elif ondas.finalizado == True:
            estado = "vitoria"
            historico.salvar_partida(nome_jogador, ondas.ondas, jogador.vidas, jogador.dinheiro, estado, ondas.modo_infinito)
    tela.blit(mapa, (0, 0))
    pygame.draw.lines(tela, lib.terra, False, lib.caminho, 70)
    for ponto in lib.caminho:
        pygame.draw.circle(tela, lib.terra, ponto, 35)
    torres.desenhar_alcance(tela)
    inimigos.desenhar_magos(tela, mago)
    torres.desenhar_torres(tela, imagens_torres)
    ataques.desenhar_raios(tela)
    if estado == "jogando" and torres.torre_selecionada == None:
        torres.desenhar_previa(tela, imagens_torres, lib.caminho)
    interfaces.desenhar_paineis(tela)
    interfaces.desenhar_ondas(tela, fonte)
    interfaces.desenhar_vidas(tela, fonte)
    interfaces.desenhar_dinheiro(tela, fonte)
    interfaces.desenhar_selecao(tela, fonte)
    interfaces.desenhar_atributos(tela, fonte_atributos)
    if estado == "menu":
        interfaces.desenhar_menu(tela, fonte, fonte_titulo, fundo_menu)
    elif estado in ["vitoria", "derrota"]:
        interfaces.desenhar_resultado(tela, fonte, fonte_titulo, estado)
    pygame.display.update()
    relogio.tick(60)
pygame.quit()