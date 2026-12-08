import pygame
import lib_1 as lib
pygame.init()
tela = pygame.display.set_mode((lib.Largura, lib.Altura))
pygame.display.set_caption("Tower Defense")
relogio = pygame.time.Clock()
mapa = pygame.image.load("Ursos-sem-Curso-PyGame-Tower-Defense-\img\mapa.jpg")
mapa = pygame.transform.scale(mapa, (lib.Largura, lib.Altura))
zumbi = pygame.image.load("Ursos-sem-Curso-PyGame-Tower-Defense-\img\zumbi.png").convert_alpha()
zumbi = pygame.transform.scale(zumbi, (50, 50))
zumbi_x = lib.caminho[0][0]
zumbi_y = lib.caminho[0][1]
velocidade = 2
destino = 1
rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    zumbi_x, zumbi_y, destino = lib.movimentar_zumbi(zumbi_x, zumbi_y, destino, lib.caminho, velocidade)
    tela.blit(mapa, (0, 0))
    pygame.draw.lines(tela, lib.gelo, False, lib.caminho, 70)
    for ponto in lib.caminho:
        pygame.draw.circle(tela, lib.gelo, ponto, 35)
    tela.blit(zumbi, (zumbi_x - 25, zumbi_y - 25))
    pygame.display.update()
    relogio.tick(60)
pygame.quit()