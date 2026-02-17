import pygame
from herramientas import cargar_imagen

# CONFIGURACIÓN
ANCHO, ALTO = 800, 600
def cargar_ventana():
    """
    Inicializa y retorna la ventana principal de Pygame con las dimensiones configuradas.
    """
    VENTANA = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("The Lord of the Strings")
    return VENTANA

# FUENTE
def cargar_fuente():
    """
    Carga la fuente tipográfica principal del juego.
    """
    fuente = pygame.font.Font("lotr_pygame/statics/fuentes/PressStart2P-Regular.ttf", 15)
    return fuente

# ICONO
def carga_icono():
    """
    Carga y establece el icono de la ventana de la aplicación.
    """
    icono = cargar_imagen("lotr_pygame/statics/logo.png", usar_alpha=True)
    pygame.display.set_icon(icono)
    return icono