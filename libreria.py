import pygame
import sys

# Inicializar Pygame
pygame.init()

# Tamaño de la ventana
ANCHO = 800
ALTO = 600
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Mi primer juego con Pygame")


NEGRO = (0, 0, 0)
AZUL = (0, 150, 255)
ROJO = (255, 0, 0)

x = ANCHO // 2
y = ALTO // 2
radio = 40
velocidad = 5


while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()


    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        x -= velocidad
    if teclas[pygame.K_RIGHT]:
        x += velocidad
    if teclas[pygame.K_UP]:
        y -= velocidad
    if teclas[pygame.K_DOWN]:
        y += velocidad


    x = max(radio, min(ANCHO - radio, x))
    y = max(radio, min(ALTO - radio, y))


    ventana.fill(AZUL)
    pygame.draw.circle(ventana, ROJO, (x, y), radio)

    # Actualizar pantalla
    pygame.display.flip()

    # Controlar la velocidad del bucle
    pygame.time.Clock().tick(60)
