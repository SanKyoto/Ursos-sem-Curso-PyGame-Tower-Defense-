import pygame
import interfaces
import biblioteca as lib
import inimigos
import ondas
import jogador
import torres
import ataques
pygame.init()
tela = pygame.display.set_mode((lib.Largura, lib.Altura))
pygame.display.set_caption("Tower Defense")
relogio = pygame.time.Clock()
mapa = pygame.image.load("Ursos-sem-Curso-PyGame-Tower-Defense-\img\mapa.png")
mapa = pygame.transform.scale(mapa, (lib.Largura, lib.Altura))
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
fonte = pygame.font.SysFont("Arial", 30)
rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_1:
                torres.selecionar_torre("gelo")
            elif evento.key == pygame.K_2:
                torres.selecionar_torre("fogo")
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1:
                x, y = evento.pos
                torres.criar_torre(x, y, lib.caminho)
        if evento.type == pygame.QUIT:
            rodando = False
    ondas.gerar_magos(lib.caminho)
    inimigos.movimentar_magos(lib.caminho)
    ataques.atacar()
    ataques.atualizar_raios()
    if jogador.vidas <= 0:
        rodando = False
    ondas.proxima_onda()
    tela.blit(mapa, (0, 0))
    pygame.draw.lines(tela, lib.terra, False, lib.caminho, 70)
    for ponto in lib.caminho:
        pygame.draw.circle(tela, lib.terra, ponto, 35)
    inimigos.desenhar_magos(tela, mago)
    torres.desenhar_torres(tela, imagens_torres)
    ataques.desenhar_raios(tela)
    interfaces.desenhar_ondas(tela, fonte)
    interfaces.desenhar_vidas(tela, fonte)
    interfaces.desenhar_dinheiro(tela, fonte)
    interfaces.desenhar_selecao(tela, fonte)
    pygame.display.update()
    relogio.tick(60)
pygame.quit()