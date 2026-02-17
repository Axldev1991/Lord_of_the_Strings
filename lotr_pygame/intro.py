from herramientas import *

def presentacion(ventana, fuente, alpha, musica_empezada, fondo_dibujado):
    """
    Controlador principal de la escena de presentación (splash screen).
    Gestiona el fade-in inicial y espera input del usuario para continuar.
    """
    fondo = cargar_imagen("lotr_pygame/statics/fondos/presentacion.jpg", usar_alpha=True)

    if alpha < 255:
        alpha, musica_empezada = ejecutar_presentacion(ventana, 1.2, fondo, alpha, musica_empezada,"lotr_pygame/statics/sonidos/onering_theme.mp3")
    else:
        if not fondo_dibujado:
            ventana.blit(fondo, (0, 0))
            fondo_dibujado = True

    musica_terminada = not pygame.mixer.music.get_busy()
    if musica_terminada:
        mostrar_texto(ventana, "Presione cualquier tecla", fuente, (400, 565), (255, 191, 39))

    return alpha, musica_empezada, fondo_dibujado, musica_terminada


def ejecutar_presentacion(ventana, fade_velocidad, imagen, alpha, musica_empezada, path_musica):
    """
    Ejecuta el efecto visual de fade-in (aparecer gradualmente) de la imagen de fondo
    y comienza la música.
    """
    """Muestra progresivamente la imagen con fade-in, y reproduce música si no empezó aún."""

    # Iniciar la música si aún no empezó
    if not musica_empezada:
        iniciar_musica(path_musica,0.03,False)
        musica_empezada = True

    # Actualizar alpha para el fade
    if alpha < 255:
        alpha += fade_velocidad
        if alpha > 255:
            alpha = 255
        imagen_actual = aplicar_transparencia(imagen, alpha)
    else:
        imagen_actual = imagen  # ya sin transparencia

    # Dibujar imagen
    ventana.fill("Black")
    ventana.blit(imagen_actual, (0, 0))
    pygame.display.update()

    return alpha, musica_empezada
