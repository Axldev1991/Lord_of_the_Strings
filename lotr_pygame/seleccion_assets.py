from herramientas import cargar_imagen
from herramientas import iniciar_musica
import pygame

def assets_seleccionados(estado):
    """
    Selecciona y carga los sprites del enemigo, fondo y terreno correspondientes
    al nivel actual y la dificultad de la pregunta.
    Envía las imagenes ya cargadas (surfaces).
    """

    fondo = cargar_imagen("lotr_pygame/statics/fondos/nivel1.jpg")
    terreno = cargar_imagen("lotr_pygame/statics/terrenos/terreno1.png", usar_alpha=True)
    enemigo = cargar_imagen("lotr_pygame/statics/enemigos/orco1.png", usar_alpha=True)

    nivel = estado["nivel"]
    dif_pregunta = estado["pregunta_en_uso"]["dificultad"]

    if nivel < 10:
        fondo = cargar_imagen("lotr_pygame/statics/fondos/nivel1.jpg")
        terreno = cargar_imagen("lotr_pygame/statics/terrenos/terreno1.png", usar_alpha=True)
        if dif_pregunta == "facil":
            enemigo = cargar_imagen("lotr_pygame/statics/enemigos/orco1.png", usar_alpha=True)
        elif dif_pregunta == "media":
            enemigo = cargar_imagen("lotr_pygame/statics/enemigos/orco2.png", usar_alpha=True)
        else:
            enemigo = cargar_imagen("lotr_pygame/statics/enemigos/orco3.png", usar_alpha=True)
            

    elif nivel == 10:
        enemigo = cargar_imagen("lotr_pygame/statics/enemigos/troll.png", usar_alpha=True)
        fondo = cargar_imagen("lotr_pygame/statics/fondos/nivel1.jpg")
        terreno = cargar_imagen("lotr_pygame/statics/terrenos/terreno1.png", usar_alpha=True)

    elif nivel < 20:
        fondo = cargar_imagen("lotr_pygame/statics/fondos/nivel2.jpg")
        terreno = cargar_imagen("lotr_pygame/statics/terrenos/terreno2.png", usar_alpha=True)
        if dif_pregunta == "facil":
            enemigo = cargar_imagen("lotr_pygame/statics/enemigos/gollum.png", usar_alpha=True)
        elif dif_pregunta == "media":
            enemigo = cargar_imagen("lotr_pygame/statics/enemigos/haradrim1.png", usar_alpha=True)
        else:
            enemigo = cargar_imagen("lotr_pygame/statics/enemigos/haradrim2.png", usar_alpha=True)
    
    elif nivel == 20:
        enemigo = cargar_imagen("lotr_pygame/statics/enemigos/balrog.png", usar_alpha=True)
        fondo = cargar_imagen("lotr_pygame/statics/fondos/nivel2.jpg")
        terreno = cargar_imagen("lotr_pygame/statics/terrenos/terreno2.png", usar_alpha=True)

    elif nivel < 30:
        fondo = cargar_imagen("lotr_pygame/statics/fondos/nivel3.jpg")
        terreno = cargar_imagen("lotr_pygame/statics/terrenos/terreno3.png", usar_alpha=True)
        if dif_pregunta == "facil":
            enemigo = cargar_imagen("lotr_pygame/statics/enemigos/jinete.png", usar_alpha=True)
        elif dif_pregunta == "media":
            enemigo = cargar_imagen("lotr_pygame/statics/enemigos/reybrujo.png", usar_alpha=True)
        else:
            enemigo = cargar_imagen("lotr_pygame/statics/enemigos/saruman.png", usar_alpha=True)

    elif nivel == 30:
        enemigo = cargar_imagen("lotr_pygame/statics/enemigos/sauron2.png", usar_alpha=True)
        fondo = cargar_imagen("lotr_pygame/statics/fondos/nivel4.jpg")
        terreno = cargar_imagen("lotr_pygame/statics/terrenos/terreno4.png", usar_alpha=True)
    
    return enemigo, fondo, terreno

def musica_seleccionada(estado):
    """
    Gestiona la lógica de reproducción de música de fondo.
    Cambia la pista de audio según el estado del juego (menú, niveles, game over)
    y evita reiniciar el tema si ya está sonando el correcto.
    """
    estado_juego = estado["estado_juego"]
    nivel = estado["nivel"]

    if estado_juego == 1:
        path = "lotr_pygame/statics/sonidos/10 - The Council of Elrond (feat. _Aniron) (Theme for Aragorn and Arwen _).mp3"
        volumen = 0.05
    elif estado_juego == 2 and nivel <= 10:
        path = "lotr_pygame/statics/sonidos/02 - Concerning Hobbits.mp3"
        volumen = 0.05
    elif estado_juego == 2 and nivel <= 20:
        path = "lotr_pygame/statics/sonidos/13 - The Bridge of Khazad Dum.mp3"
        volumen = 0.02
    elif estado_juego == 2 and nivel < 30:
        path = "lotr_pygame/statics/sonidos/16 - Amon Hen.mp3"
        volumen = 0.05
    elif estado_juego == 2 and nivel == 30:
        path = "lotr_pygame/statics/sonidos/07 - A Knife in the Dark.mp3"
        volumen = 0.05
    elif estado_juego == 3 or estado_juego == 4:
        path = "lotr_pygame/statics/sonidos/18 - May It Be.mp3"
        volumen = 0.05
    else:
        return False  # No música si no hay match

    # Solo reproducir si cambió la música
    if estado.get("musica_actual") != path:
        iniciar_musica(path, volumen)
        estado["musica_actual"] = path

    return not pygame.mixer.music.get_busy()


def efectos_sonido():
    """
    Carga y configura los efectos de sonido del juego (daño, ataques, voces de enemigos)
    en un diccionario para su fácil acceso.
    """
    sonido = {}

    sonido["balrog"] = pygame.mixer.Sound("lotr_pygame/statics/sonidos/soniditos/balrog.mp3")
    sonido["sauron"] = pygame.mixer.Sound("lotr_pygame/statics/sonidos/soniditos/sauron.mp3")
    sonido["troll"] = pygame.mixer.Sound("lotr_pygame/statics/sonidos/soniditos/troll.mp3")


    sonido["daño_enemigo"] = pygame.mixer.Sound("lotr_pygame/statics/sonidos/soniditos/daño_enemigo.mp3")
    sonido["daño_enemigo"].set_volume(0.1)

    sonido["daño_personaje"] = pygame.mixer.Sound("lotr_pygame/statics/sonidos/soniditos/daño_personaje.mp3")
    sonido["daño_personaje"].set_volume(0.1)

    return sonido