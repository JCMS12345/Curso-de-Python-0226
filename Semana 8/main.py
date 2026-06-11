import pygame
import random
import math

pygame.init()
pantalla = pygame.display.set_mode((800, 600))

pygame.display.set_caption("Invazores espaciales")

fondo = pygame.image.load("Fondo.jpg")

img_jugador = pygame.image.load("cohete.png")

jugador_x = 368
jugador_y = 500
jugador_x_cambio = 0

##inicia la funcion
def jugador(x, y):
    pantalla.blit(img_jugador, (x, y))

img_enemigo = []
enemigo_x = []
enemigo_y = []
enemigo_x_cambio = []
enemigo_y_cambio = []
cantidad_enemigos = 8

for e in range(cantidad_enemigos):
    img_enemigo.append(pygame.image.load("enemigo.png"))
    enemigo_x.append(random.randint(0, 736))
    enemigo_y.append(random.randint(50, 200))
    enemigo_x_cambio.append(0.5)
    enemigo_y_cambio.append(50)

def enemigo(x, y, ene):
    pantalla.blit(img_enemigo[ene], (x, y))

img_bala = pygame.image.load("bala.png")
bala_x = 0
bala_y = 0
bala_x_cambio = 0
bala_y_cambio = 3
bala_visible = False

def disparar_bala(x, y):
    global bala_visible
    bala_visible = True
    pantalla.blit(img_bala, (x +16, y +10))

def hay_colision(x_1, y_1, x_2, y_2):
    distancia = math.sqrt((x_1 - x_2)**2 + (y_1 - y_2)**2)
    if distancia < 27:
        return True
    else:
        return False

puntaje = 0
fuente = pygame.font.Font("Fastest.ttf", 20)
texto_x = 0
texto_y = 0

def mostrar_puntaje(x,y):
    texto = fuente.render(f"Puntaje: {puntaje}", True, (255, 255, 255))
    pantalla.blit(texto, (x, y))

fuente_final = pygame.font.Font("Fastest.ttf", 40)

def texto_final():
    mi_fuente_final =  fuente_final.render("JUEGO TERMINADO", True, (255, 255, 255))
    pantalla.blit(mi_fuente_final, (60, 200))

se_ejecuta = True
while se_ejecuta:

    pantalla.blit(fondo, (0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            se_ejecuta = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                jugador_x_cambio = - 1
            if event.key == pygame.K_RIGHT:
                jugador_x_cambio = 1
            if event.key == pygame.K_SPACE:
                if not bala_visible:
                    bala_x = jugador_x
                    disparar_bala(bala_x, bala_y)


        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                jugador_x_cambio = 0

    jugador_x += jugador_x_cambio

    if jugador_x <= 0:
        jugador_x = 0
    elif jugador_x >= 736:
        jugador_x = 736

    for e in range(cantidad_enemigos):
        enemigo(enemigo_x[e], enemigo_y[e], e)

        if enemigo_y[e] > 500:
            for k in range(cantidad_enemigos):
                enemigo_y[k] = 100
            texto_final()
            break

        if enemigo_x[e] >= 736:
            enemigo_x_cambio[e] = -0.5
            enemigo_y[e] += enemigo_y_cambio[e]
        elif enemigo_x[e] <= 0:
            enemigo_x_cambio[e] = 0.5
            enemigo_y[e] += enemigo_y_cambio[e]

        colision = hay_colision(enemigo_x[e], enemigo_y[e], bala_x, bala_y)
        if colision:
            bala_y = 500
            puntaje += 1
            bala_visible = False

            enemigo_x[e] = random.randint(0, 736)
            enemigo_y[e] = random.randint(50, 200)

        enemigo_x[e] += enemigo_x_cambio[e]

    if bala_y <= -64:
        bala_y = 500
        bala_visible = False

    if bala_visible:
        disparar_bala(bala_x, bala_y)
        bala_y -= bala_y_cambio

    jugador(jugador_x, jugador_y)

    mostrar_puntaje(texto_x, texto_y)
    pygame.display.update()

