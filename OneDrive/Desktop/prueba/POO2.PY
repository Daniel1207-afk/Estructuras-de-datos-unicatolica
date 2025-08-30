import pygame
import random
import sys
import tkinter as tk
from tkinter import messagebox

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

def reiniciar_juego():
    """Restablece el estado del juego a sus valores iniciales."""
    global pac_x, pac_y, puntos, fan_x, fan_y, mapa
    pac_x, pac_y = 1, 1
    fan_x, fan_y = 10, 5
    puntos = 0  # Reiniciar el contador de puntos

    # Restaurar el mapa con los puntos en su posición original
    mapa = [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 3, 3, 3, 3, 2, 3, 1, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 1],
        [1, 3, 1, 1, 3, 1, 3, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 3, 1],
        [1, 3, 3, 1, 3, 3, 3, 1, 3, 3, 3, 1, 3, 3, 2, 1, 3, 1, 3, 1],
        [1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 3, 1, 3, 1],
        [1, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1],
        [1, 3, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 3, 1],
        [1, 3, 3, 3, 3, 2, 3, 1, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ]

    # Restaurar los puntos blancos
    for y in range(MAPA_ALTO):
        for x in range(MAPA_ANCHO):
            if mapa[y][x] == 3:
                mapa[y][x] = 2  # Convertir caminos en puntos blancos
    
mapa = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 3, 3, 3, 3, 2, 3, 1, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 1],
    [1, 3, 1, 1, 3, 1, 3, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 3, 1],
    [1, 3, 3, 1, 3, 3, 3, 1, 3, 3, 3, 1, 3, 3, 2, 1, 3, 1, 3, 1],
    [1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 3, 1, 3, 1],
    [1, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1],
    [1, 3, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 3, 1],
    [1, 3, 3, 3, 3, 2, 3, 1, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]




# Definir el mapa del juego
mapa = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 3, 3, 3, 3, 2, 3, 1, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 1],
    [1, 3, 1, 1, 3, 1, 3, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 3, 1],
    [1, 3, 3, 1, 3, 3, 3, 1, 3, 3, 3, 1, 3, 3, 2, 1, 3, 1, 3, 1],
    [1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 3, 1, 3, 1],
    [1, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1],
    [1, 3, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 3, 1],
    [1, 3, 3, 3, 3, 2, 3, 1, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

for y in range(MAPA_ALTO):
    for x in range(MAPA_ANCHO):
        if mapa[y][x] == 3:
            mapa[y][x] = 2

def mover_pacman(dx, dy):
    global pac_x, pac_y, puntos
    nuevo_x = pac_x + dx
    nuevo_y = pac_y + dy
    if 0 <= nuevo_x < MAPA_ANCHO and 0 <= nuevo_y < MAPA_ALTO and mapa[nuevo_y][nuevo_x] != 1:
        pac_x, pac_y = nuevo_x, nuevo_y
        if mapa[pac_y][pac_x] == 2:
            puntos += 5
            mapa[pac_y][pac_x] = 0

def mover_fantasma():
    global fan_x, fan_y
    distancia_x = pac_x - fan_x
    distancia_y = pac_y - fan_y
    
    if abs(distancia_x) + abs(distancia_y) <= 5:
        if abs(distancia_x) > abs(distancia_y):
            if distancia_x > 0 and mapa[fan_y][fan_x + 1] != 1:
                fan_x += 1
            elif distancia_x < 0 and mapa[fan_y][fan_x - 1] != 1:
                fan_x -= 1
        else:
            if distancia_y > 0 and mapa[fan_y + 1][fan_x] != 1:
                fan_y += 1
            elif distancia_y < 0 and mapa[fan_y - 1][fan_x] != 1:
                fan_y -= 1
    else:
        movimientos = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        random.shuffle(movimientos)
        for dx, dy in movimientos:
            nuevo_x = fan_x + dx
            nuevo_y = fan_y + dy
            if 0 <= nuevo_x < MAPA_ANCHO and 0 <= nuevo_y < MAPA_ALTO and mapa[nuevo_y][nuevo_x] != 1:
                fan_x, fan_y = nuevo_x, nuevo_y
                break

def mostrar_game_over(mensaje):
    pantalla.fill(NEGRO)
    font = pygame.font.Font(None, 74)
    texto = font.render(mensaje, True, ROJO)
    pantalla.blit(texto, (ANCHO // 2 - 100, ALTO // 2 - 50))
    pygame.display.flip()
    pygame.time.delay(2000)
    preguntar_volver_a_jugar("¿Quieres jugar de nuevo?")
    texto_rect = texto.get_rect(center=(MAPA_ANCHO * TAMANO_CELDA // 2, MAPA_ALTO * TAMANO_CELDA // 2))

def preguntar_volver_a_jugar(mensaje):
    root = tk.Tk()
    root.withdraw()
    respuesta = messagebox.askyesno("Fin del juego", mensaje)
    if respuesta:
        reiniciar_juego()
    else:
        pygame.quit()
        sys.exit()

def dibujar_puntaje():
    font = pygame.font.Font(None, 36)
    texto = font.render(f"Puntos: {puntos}", True, BLANCO)
    pantalla.blit(texto, (10, 10))


def comprobar_ganador():
    if all(celda != 2 for fila in mapa for celda in fila):  # Si no hay más puntos en el mapa
        pantalla.fill(NEGRO)
        font = pygame.font.Font(None, 74)
        texto = font.render("WINNER!", True, AMARILLO)
        
        # Centrar el texto en la pantalla
        texto_rect = texto.get_rect(center=(MAPA_ANCHO * TAMANO_CELDA // 2, MAPA_ALTO * TAMANO_CELDA // 2))
        pantalla.blit(texto, texto_rect)

        pygame.display.flip()
        pygame.time.delay(2000)  # Espera 2 segundos antes de preguntar si reiniciar

        preguntar_volver_a_jugar("¡Ganaste! ¿Quieres jugar de nuevo?")


ejecutando = True
while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        mover_pacman(-1, 0)
    if teclas[pygame.K_RIGHT]:
        mover_pacman(1, 0)
    if teclas[pygame.K_UP]:
        mover_pacman(0, -1)
    if teclas[pygame.K_DOWN]:
        mover_pacman(0, 1)
    
    mover_fantasma()
    
    if (pac_x, pac_y) == (fan_x, fan_y):
        mostrar_game_over("GAME OVER")
    
    # Comprobar si el jugador ha ganado
    if comprobar_ganador():
        mostrar_game_over("¡YOU WIN!")

    # Mostrar en la pantalla
    pantalla.fill(NEGRO)
    for y in range(MAPA_ALTO):
        for x in range(MAPA_ANCHO):
            if mapa[y][x] == 1:
                pygame.draw.rect(pantalla, AZUL, (x * TAMANO_CELDA, y * TAMANO_CELDA, TAMANO_CELDA, TAMANO_CELDA))
            elif mapa[y][x] == 2:
                pygame.draw.circle(pantalla, BLANCO, (x * TAMANO_CELDA + TAMANO_CELDA // 2, y * TAMANO_CELDA + TAMANO_CELDA // 2), TAMANO_CELDA // 4)

    pygame.draw.circle(pantalla, AMARILLO, (pac_x * TAMANO_CELDA + TAMANO_CELDA // 2, pac_y * TAMANO_CELDA + TAMANO_CELDA // 2), TAMANO_CELDA // 2)
    pygame.draw.circle(pantalla, ROJO, (fan_x * TAMANO_CELDA + TAMANO_CELDA // 2, fan_y * TAMANO_CELDA + TAMANO_CELDA // 2), TAMANO_CELDA // 2)
    dibujar_puntaje()

    pygame.display.flip()
    pygame.time.delay(velocidad)