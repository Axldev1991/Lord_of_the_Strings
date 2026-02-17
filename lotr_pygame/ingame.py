from herramientas import *
from manejo_de_archivos import *
from preguntas_func import *
from menu_inicio import *
from seleccion_assets import *
from calculos_funciones import *
import pygame

def ingame(ventana, estado, archivos):
    """
    Función principal de la pantalla de juego.
    Maneja el bucle de eventos, renderizado de UI, lógica de tiempo y respuestas.
    """
    mouse_pos = pygame.mouse.get_pos()
    estado["menu"] = "botones_ingame"
    preguntas_lista, player, enemigo = archivos
    estado["player"] = player

    # CARGA EL TIEMPO EN EL ESTADO
    if "inicio_temporizador" not in estado:
        estado["inicio_temporizador"] = iniciar_temporizador()
    if estado["dificultad"] and not estado["autismo"]:
        restante, terminado = tiempo_restante(estado["inicio_temporizador"])
    elif estado["autismo"]:
        # pongo el temporizador en un numero alto y en ui lo oculto
        restante, terminado = tiempo_restante(estado["inicio_temporizador"], 999)
        if "muteado" not in estado:
            estado["muteado"] = True
            pygame.mixer.music.set_volume(0) # Mutea la musica ingame
    else:
        restante, terminado = tiempo_restante(estado["inicio_temporizador"], 11)
    if terminado:
        estado["tiempo_terminado"] = True
        obtener_texto_boton(estado, "Tiempo Terminado")
    # CARGA EL TIEMPO EN EL ESTADO
    
    if estado["cargar"]:

        pregunta_en_uso = obtener_diccionario_preguntas(preguntas_lista, 1, len(preguntas_lista), estado["lista_ids"], estado["tdah"])

        estado["pregunta_en_uso"] = pregunta_en_uso
        estado["cargar"] = False
    

    # HARDCODEADO:
    fuente = pygame.font.Font("lotr_pygame/statics/fuentes/PressStart2P-Regular.ttf", 10)

    lista_botones = crear_ui(ventana, fuente, player, estado, mouse_pos, restante)

    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for boton in lista_botones:
                if boton["rectangulo"].collidepoint(event.pos):
                    if boton["accion"]:
                        boton["accion"]()
    
    #cambiamos estado["cargar"] = False

def crear_ui(ventana, fuente, player: dict, estado, mouse_pos, tiempo_restante):
    """
    Renderiza y gestiona todos los elementos visuales de la interfaz de juego:
    fondo, personajes, pregunta, botones, vidas, tiempo y texto informativo.
    También aplica filtros de accesibilidad si están activos.
    """


    ui_preguntas = cargar_imagen("lotr_pygame/statics/ui/fondo_preguntas.png", usar_alpha=True)
    personaje = cargar_imagen("lotr_pygame/statics/personajes/frodo.png", usar_alpha=True)
    enemigo, fondo, terreno = assets_seleccionados(estado)

    ventana.blit(fondo, (0, 0))
    ventana.blit(terreno, (253, 156))
    ventana.blit(enemigo, (430, (250 - enemigo.get_height()) )) # Para que coloque la imagen desde abajo a la izquierda
    ventana.blit(personaje, (300, (250 - personaje.get_height()) ))
    ventana.blit(ui_preguntas, (0, 376))

    # TEXTO
    preguntas = estado["pregunta_en_uso"]
    acomodar_texto(ventana, preguntas["pregunta"], fuente, (400, 402), (0, 0, 0), 500)
    lista_botones = cargar_opciones(ventana, fuente, mouse_pos, estado)
    cargar_plus(ventana, estado["nombre"], estado["perfil_jugador"]["puntaje"], (40,30))
    cargar_plus(ventana, "Dificultad", preguntas["dificultad"], (270,30))
    cargar_plus(ventana, "Nivel", estado["nivel"], (40,50))

    cargar_vida(ventana, estado["player"]["vidas"])

    # TIEMPO
    if not estado["autismo"]:
        tiempo = formatear_tiempo(tiempo_restante)
        fuente = pygame.font.Font("lotr_pygame/statics/fuentes/PressStart2P-Regular.ttf", 15)
        mostrar_texto(ventana, tiempo, fuente, (400, 59), (247, 186, 78))
    # TIEMPO

    if estado["daltonismo"]:
        aplicar_filtro_sepia(ventana)

    return lista_botones 

def cargar_vida(ventana, vidas):
    """
    Dibuja los corazones correspondientes a la vida del jugador en la interfaz.
    """
    # total vida = 40
    primer_tl_bl = 564
    primer_tr = 564.5
    primer_br = 564.9
    vidas_rango = ((vidas - 1) // 4) + 1

    for index in range(vidas_rango):
        crear_corazon(ventana, primer_tl_bl, primer_tr, primer_br, vidas, vidas_rango, index)
        primer_tl_bl += 20
        primer_tr += 20
        primer_br += 20

def cargar_opciones(ventana, fuente, mouse_pos, estado):
    """
    Genera y dibuja los botones con las opciones de respuesta para la pregunta actual.
    """
    posiciones = [(110, 455),(420, 455),(110, 515),(420, 515)]
    lista_botones = []
    
    opciones = estado["pregunta_en_uso"]["opciones"]

    for i in range(len(opciones)):
        opcion = { "texto": f"{opciones[i]}", "accion": "obtener_texto_boton" }
        estado["botones"]["botones_ingame"]["botones"].append(opcion)
        
        boton = crear_dibujar_boton_normal(ventana, mouse_pos, fuente, posiciones[i], estado, i)
        lista_botones.append(boton)
    return lista_botones
        

def crear_corazon(ventana, primer_tl_bl, primer_tr, primer_br, vidas, vidas_rango, index):
    """
    Función auxiliar para dibujar las partes de un corazón (tl, tr, bl, br)
    según cuántos cuartos de vida le quedan al jugador.
    """
    
    ui_corazon_tl = cargar_imagen("lotr_pygame/statics/ui/corazon_tl.png", usar_alpha=True)
    ui_corazon_tr = cargar_imagen("lotr_pygame/statics/ui/corazon_tr.png", usar_alpha=True)
    ui_corazon_bl = cargar_imagen("lotr_pygame/statics/ui/corazon_bl.png", usar_alpha=True)
    ui_corazon_br = cargar_imagen("lotr_pygame/statics/ui/corazon_br.png", usar_alpha=True)
    
    # 10- 40 39 38 37  
    # 9-  36 35 34 33 
    # 8-  32 31 30 29
    # 7-  28 27 26 25
    # 6-  24 23 22 21
    # 5-  20 19 18 17
    # 4-  16 15 14 13
    # 3-  12 11 10 09
    # 2-  08 07 06 05
    # 1-  04 03 02 01
    # CADA 20
    if ((vidas+1)%4) == 0 and vidas_rango == index + 1:
        ventana.blit(ui_corazon_tl, (primer_tl_bl, 30))
        ventana.blit(ui_corazon_tr, (primer_tr, 30))
        ventana.blit(ui_corazon_bl, (primer_tl_bl, 30.9))
    elif ((vidas+2)%4) == 0 and vidas_rango == index + 1:
        ventana.blit(ui_corazon_tl, (primer_tl_bl, 30))
        ventana.blit(ui_corazon_bl, (primer_tl_bl, 30.9))
    elif ((vidas+3)%4) == 0 and vidas_rango == index + 1:
        ventana.blit(ui_corazon_tl, (primer_tl_bl, 30))
    else:
        ventana.blit(ui_corazon_tl, (primer_tl_bl, 30))
        ventana.blit(ui_corazon_tr, (primer_tr, 30))
        ventana.blit(ui_corazon_bl, (primer_tl_bl, 30.9))
        ventana.blit(ui_corazon_br, (primer_br, 30.9))


def cargar_plus(ventana, texto, cantidad, posicion):
    """
    Muestra inforamción auxiliar en pantalla (ej: Puntaje, Nivel) con formato clave:valor.
    """
    fuente = pygame.font.Font("lotr_pygame/statics/fuentes/PressStart2P-Regular.ttf", 15)
    texto = f"{texto}:{cantidad}"
    mostrar_texto(ventana, texto, fuente, posicion, (247, 186, 78), False)



