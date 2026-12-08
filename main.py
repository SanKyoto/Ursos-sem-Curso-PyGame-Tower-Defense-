import pygame
import lib_1 as lib
pygame.init()
tela = pygame.display.set_mode((lib.Largura, lib.Altura))
pygame.display.set_caption("Tower Defense")
relogio = pygame.time.Clock()
mapa = pygame.image.load("Ursos-sem-Curso-PyGame-Tower-Defense-\img\mapa.jpg")
mapa = pygame.transform.scale(mapa, (lib.Largura, lib.Altura))
rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    tela.blit(mapa, (0, 0))
    pygame.draw.lines(tela, lib.gelo, False, lib.caminho, 70)
    pygame.display.update()
    relogio.tick(60)
pygame.quit()