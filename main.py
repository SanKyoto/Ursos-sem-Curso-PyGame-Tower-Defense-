import pygame
pygame.init()

tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Tower Defense")
rodando = True
relogio = pygame.time.Clock()
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    pygame.display.update()
    relogio.tick(60)
pygame.quit()