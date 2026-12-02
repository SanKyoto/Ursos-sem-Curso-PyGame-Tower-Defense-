
import pygame

# Inicializar o pygame
pygame.init()

# Configurações da janela
LARGURA = 1000
ALTURA = 700

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Tower Defense")

# Cores
BRANCO = (255, 255, 255)
VERDE = (50, 150, 50)

# Loop principal
rodando = True

while rodando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    tela.fill(VERDE)

    pygame.display.update()

pygame.quit()
