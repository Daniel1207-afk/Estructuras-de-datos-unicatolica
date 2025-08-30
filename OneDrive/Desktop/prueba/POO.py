import pygame
import random
import sys

# Inicializar pygame
pygame.init()

# Definir constantes
MAPA_ANCHO = 20
MAPA_ALTO = 9
ANCHO, ALTO = 1200, 800
TAMANO_CELDA = min(ANCHO // MAPA_ANCHO, ALTO // MAPA_ALTO)

pantalla = pygame.display.set_mode((MAPA_ANCHO * TAMANO_CELDA, MAPA_ALTO * TAMANO_CELDA))
pygame.display.set_caption("Comecocos")

# Definir colores
NEGRO = (0, 0, 0)
AZUL = (0, 0, 255)
AMARILLO = (255, 255, 0)
BLANCO = (255, 255, 255)
ROJO = (255, 0, 0)

# Definir variables del juego
pac_x, pac_y = 1, 1
fan_x, fan_y = 10, 5
puntos = 0
velocidad = 100

# Definir mapa del juego
mapa = [[0 for _ in range(MAPA_ANCHO)] for _ in range(MAPA_ALTO)]

def reiniciar_juego():
    """Reinicia el juego y genera un nuevo mapa."""
    global pac_x, pac_y, fan_x, fan_y, puntos
    pac_x, pac_y = 1, 1
    fan_x, fan_y = 10, 5
    puntos = 0
    for y in range(MAPA_ALTO):
        for x in range(MAPA_ANCHO):
            mapa[y][x] = 0 if random.random() > 0.2 else 1
    # Asegurar que las posiciones iniciales no sean paredes
    mapa[pac_y][pac_x] = 0
    mapa[fan_y][fan_x] = 0

def mover_pacman(dx, dy):
    """Mueve a Pac-Man si la celda de destino no es una pared."""
    global pac_x, pac_y, puntos
    nuevo_x = pac_x + dx
    nuevo_y = pac_y + dy
    if 0 <= nuevo_x < MAPA_ANCHO and 0 <= nuevo_y < MAPA_ALTO and mapa[nuevo_y][nuevo_x] == 0:
        pac_x, pac_y = nuevo_x, nuevo_y
        puntos += 1

def mover_fantasma():
    """Mueve el fantasma de manera aleatoria."""
    global fan_x, fan_y
    movimientos = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    random.shuffle(movimientos)
    for dx, dy in movimientos:
        nuevo_x = fan_x + dx
        nuevo_y = fan_y + dy
        if 0 <= nuevo_x < MAPA_ANCHO and 0 <= nuevo_y < MAPA_ALTO and mapa[nuevo_y][nuevo_x] == 0:
            fan_x, fan_y = nuevo_x, nuevo_y
            break

def mostrar_game_over():
    """Muestra la pantalla de 'Game Over' con pygame."""
    pantalla.fill(NEGRO)
    font = pygame.font.Font(None, 74)
    texto = font.render("GAME OVER", True, ROJO)
    pantalla.blit(texto, (ANCHO // 3, ALTO // 3))
    pygame.display.flip()
    pygame.time.delay(2000)
    preguntar_volver_a_jugar()

def preguntar_volver_a_jugar():
    """Pregunta si el jugador quiere volver a jugar sin usar tkinter."""
    font = pygame.font.Font(None, 50)
    texto1 = font.render("¿Jugar de nuevo? (S/N)", True, BLANCO)
    pantalla.blit(texto1, (ANCHO // 3, ALTO // 2))
    pygame.display.flip()

    esperando_respuesta = True
    while esperando_respuesta:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_s:
                    reiniciar_juego()
                    esperando_respuesta = False
                elif evento.key == pygame.K_n:
                    pygame.quit()
                    sys.exit()

# Bucle principal
reiniciar_juego()
corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                mover_pacman(-1, 0)
            elif evento.key == pygame.K_RIGHT:
                mover_pacman(1, 0)
            elif evento.key == pygame.K_UP:
                mover_pacman(0, -1)
            elif evento.key == pygame.K_DOWN:
                mover_pacman(0, 1)

    mover_fantasma()

    if pac_x == fan_x and pac_y == fan_y:
        mostrar_game_over()

    pantalla.fill(NEGRO)
    for y in range(MAPA_ALTO):
        for x in range(MAPA_ANCHO):
            color = BLANCO if mapa[y][x] == 0 else AZUL
            pygame.draw.rect(pantalla, color, (x * TAMANO_CELDA, y * TAMANO_CELDA, TAMANO_CELDA, TAMANO_CELDA))

    pygame.draw.circle(pantalla, AMARILLO, (pac_x * TAMANO_CELDA + TAMANO_CELDA // 2, pac_y * TAMANO_CELDA + TAMANO_CELDA // 2), TAMANO_CELDA // 3)
    pygame.draw.rect(pantalla, ROJO, (fan_x * TAMANO_CELDA, fan_y * TAMANO_CELDA, TAMANO_CELDA, TAMANO_CELDA))

    pygame.display.flip()
    pygame.time.delay(velocidad)

pygame.quit()