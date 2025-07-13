import pygame
from herramientas import cargar_imagen

# CONFIGURACIÓN
ANCHO, ALTO = 800, 600
def cargar_ventana():
    VENTANA = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("The Lord of the Strings")
    return VENTANA

# FUENTE
def cargar_fuente():
    fuente = pygame.font.Font("lotr_pygame/statics/fuentes/PressStart2P-Regular.ttf", 15)
    return fuente

# ICONO
def carga_icono():
    icono = cargar_imagen("lotr_pygame/statics/logo.png", usar_alpha=True)
    pygame.display.set_icon(icono)
    return icono