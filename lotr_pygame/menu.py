from herramientas import *
import pygame

def menu(ventana):
    """
    Dibuja el fondo estático de la pantalla del menú principal.
    """
    fondo = cargar_imagen("lotr_pygame/statics/fondos/presentacion.jpg")
    nueva_imagen = pygame.transform.scale(fondo, (400, 300))

    ventana.fill("Black")
    ventana.blit(nueva_imagen, (200, 40))

