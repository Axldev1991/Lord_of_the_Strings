import sys
import pygame
from herramientas import *
from herramientas import *
from botones_funciones import manejo_botones

def felicitaciones(ventana, estado, fuente):
    """
    Renderiza la pantalla de victoria (Felicitaciones).
    Muestra el puntaje final, tiempo jugado y un botón para volver al menú.
    """
    ventana.fill("Black")
    estado["menu"] = "menu_principal"
    fondo = cargar_imagen("lotr_pygame/statics/fondos/felicitaciones.jpg")
    puntaje = str(estado["perfil_jugador"]["puntaje"])
    ventana.blit(fondo, (0, 0))

    mostrar_texto(ventana, "Tu puntaje:", fuente, (310, 480), (255, 191, 39), False)
    mostrar_texto(ventana, puntaje, fuente, (485, 480), (255, 191, 39), False)

    tiempo = estado["tiempo_jugado"]

    mostrar_texto(ventana, "Tiempo:", fuente, (310, 500), (255, 191, 39), False)
    mostrar_texto(ventana, tiempo, fuente, (440, 500), (255, 191, 39), False)

    mouse_pos = pygame.mouse.get_pos()
    boton = crear_boton(
        dimension=(230, 30),
        posicion=(290,560), 
        ventana=ventana,
        color="White",
        hover_color="Gray",
        mouse_pos=mouse_pos,
        fuente=fuente,
        texto="Volver al Menu",
        accion=manejo_botones("volver_al_menu", estado),
        click_color="Red"
    )

    dibujar_boton(ventana, boton, mouse_pos)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if boton["rectangulo"].collidepoint(event.pos):
                if boton["accion"]:
                    boton["accion"]()

    estado["releer_puntajes"] = True

    pygame.display.update()