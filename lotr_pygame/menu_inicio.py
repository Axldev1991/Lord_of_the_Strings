from herramientas import *
from configuracion import *
from botones_funciones import *

import sys
import pygame

def obtener_config_menu_actual(estado: dict):
    """
    Obtiene la configuración (lista de botones y fuente) para el menú
    que se está mostrando actualmente según estado['menu'].
    """
    menu = estado["botones"][estado["menu"]]
    botones = menu["botones"]
    fuente = globals()[menu["fuente"]]()
    config_menu = (menu,botones,fuente)
    return config_menu

def obtener_posicion_boton(menu: dict, i: int):
    """
    Calcula la posición (x, y) de un botón en función de su índice
    en la lista y el layout definido en la configuración del menú.
    """
    padding = menu["padding"]
    margin = menu["margin"]
    ancho = menu["tamaño_base"][0] + padding
    alto = menu["tamaño_base"][1] + padding

    x, y = centrar((800, 700), (ancho, alto))
    y += (alto + margin) * i
    posicion = (x,y)
    return posicion

def crear_dibujar_boton_binario(ventana,
    mouse_pos,
    fuente,        # Para acceder a color, hover_color, activo
    estado,      # Para acceder a estado[clave] y pasarlo a manejo_botones
    # Para acceder a texto y clave
    posicion_base, # Las (x, y) calculadas para esta fila de botones
    i
):
    """
    Crea y dibuja un par de botones para opciones binarias (Sí/No, Activado/Desactivado).
    Muestra el estado actual resaltando el botón correspondiente.
    """
    menu = estado["botones"][estado["menu"]]
    x, y = posicion_base
    clave = menu["botones"][i]["clave"]
    valor_estado = estado[clave]
    ancho, alto = menu["tamaño_base"]

    margin = menu["margin"]
    
    offset_boton_1 = margin #VER DE METERLO EN JSON
    
    # Render del texto descriptivo (ej. "TDAH" o "Dificultad")
    render_texto = fuente.render(menu["botones"][i]["texto"], True, "White")
    ancho_texto = 170

    ancho_paquete = ancho_texto + offset_boton_1 + (ancho * 2) + margin
    x_centrado_paquete = (800 - ancho_paquete) // 2
    text_x = x_centrado_paquete
    text_y = y + (alto - render_texto.get_height()) // 2
    ventana.blit(render_texto, (text_x, text_y))

    texto_opcion1 = menu["opcion_textos"][0]
    texto_opcion2 = menu["opcion_textos"][1]

    boton_1_activo = False
    boton_2_activo = False
    if valor_estado:
        boton_1_activo = True
    else:
        boton_2_activo = True

    pos_x_boton_1 = text_x + ancho_texto + offset_boton_1
    pos_x_boton_2 = pos_x_boton_1 + ancho + margin

    boton_1 = crear_boton(
        dimension=(ancho, alto),
        posicion=(pos_x_boton_1, y), # Puedes mantener el 150 como offset inicial del grupo de botones
        ventana=ventana,
        color=menu["color"],
        hover_color=menu["hover_color"],
        mouse_pos=mouse_pos,
        fuente=fuente,
        texto=texto_opcion1,
        accion=manejo_botones("toggle_opcion", estado, clave, True),
        click_color=menu["activo"]
    )
    boton_1["activo"] = boton_1_activo

    # Crear y Dibujar el segundo botón
    boton_2 = crear_boton(
        dimension=(ancho, alto),
        posicion=(pos_x_boton_2, y),
        ventana=ventana,
        color=menu["color"],
        hover_color=menu["hover_color"],
        mouse_pos=mouse_pos,
        fuente=fuente,
        texto=texto_opcion2,
        accion=manejo_botones("toggle_opcion", estado, clave, False),
        click_color=menu["activo"]
    )
    boton_2["activo"] = boton_2_activo

    dibujar_boton(ventana, boton_1, mouse_pos)
    dibujar_boton(ventana, boton_2, mouse_pos)
    return [boton_1, boton_2]

def crear_dibujar_boton_normal(ventana,mouse_pos,fuente,posicion_base,estado,i):
    """
    Crea y dibuja un botón estándar de navegación o acción en el menú.
    """
    menu = estado["botones"][estado["menu"]]
    dimension_personalizada = menu["botones"][i].get("dimension_personalizada")
    x, y = posicion_base
    if dimension_personalizada:
        dimension = tuple(dimension_personalizada)
        x, _ = centrar((800,700), (dimension))
    else:
        ancho = menu["tamaño_base"][0] + menu["padding"]
        alto = menu["tamaño_base"][1] + menu["padding"]
        dimension = (ancho, alto)
    
    # margin = menu["margin"]
    texto = menu["botones"][i]["texto"]
    accion = menu["botones"][i]["accion"]


    if estado["menu"] == "botones_ingame":
        boton = crear_boton(
            dimension= dimension,
            posicion= (x,y),
            ventana= ventana,
            color= menu["color"],
            hover_color= menu["hover_color"],
            mouse_pos= mouse_pos,
            fuente= fuente,
            texto= texto,
            accion= manejo_botones(accion, estado, None, None, texto),
            click_color= menu["activo"])
    else:
        boton = crear_boton(
            dimension= dimension,
            posicion= (x,y),
            ventana= ventana,
            color= menu["color"],
            hover_color= menu["hover_color"],
            mouse_pos= mouse_pos,
            fuente= fuente,
            texto= texto,
            accion= manejo_botones(accion, estado),
            click_color= menu["activo"])
    
    dibujar_boton(ventana, boton, mouse_pos)
    return boton

def dibujar_botones_menu(ventana, mouse_pos, fuente, estado):
    """
    Itera sobre la configuración de botones del menú actual y llama a las funciones
    correspondientes para dibujarlos (normales, binarios o inputs).
    """
    menu = estado["botones"][estado["menu"]]
    botones_creados = []
    i = 0

    for boton_info in menu["botones"]:                
        tipo = boton_info.get("tipo", "")
        posicion = obtener_posicion_boton(menu, i)
        
        # ----------- INPUT PERSONALIZADO ----------
        if tipo == "input_nombre":
            if estado["menu"] == "nueva_partida" or estado["menu"] == "cargar_partida":
                estado["posicion_input"] = posicion  # Guardamos posición para usar luego
                 

        # ----------- BOTONES BINARIOS ----------
        if tipo == "opcion_binaria":
            nuevos_botones = crear_dibujar_boton_binario(
                ventana= ventana,
                mouse_pos= mouse_pos,
                fuente= fuente,
                estado=estado,
                posicion_base= posicion,
                i=i
            )
            botones_creados.extend(nuevos_botones)

        else:
            # ----------- BOTONES NORMALES ----------
            boton_normal = crear_dibujar_boton_normal(
                ventana=ventana,
                mouse_pos= mouse_pos,
                fuente= fuente,
                posicion_base= posicion,
                estado= estado,
                i= i
            )
            botones_creados.append(boton_normal)
        i += 1

    return botones_creados

def dibujar_input_menu(estado, fuente, ventana, mouse_pos, mi_input):
    """
    Dibuja y gestiona la caja de texto para ingresar el nombre del jugador
    si el menú actual lo requiere (Nueva Partida / Cargar Partida).
    """
    if estado["menu"] == "nueva_partida" or estado["menu"] == "cargar_partida":
        # Usamos la posición del "botón" vacío que reservamos antes
        if "posicion_input" in estado:
            x, y = estado["posicion_input"]
        else:
            x, y = 300, 200


        input_bg_rect = pygame.Rect(x, y, 400, mi_input["Dimension"][1] + 10)
        pygame.draw.rect(ventana, "Black", input_bg_rect)


        texto_label = fuente.render("Nombre:", True, "White")
        label_x = x
        label_y = y + (mi_input["Dimension"][1] - texto_label.get_height()) // 2
        ventana.blit(texto_label, (label_x, label_y))


        input_x = label_x + texto_label.get_width() + 15
        input_y = y
        mi_input["Posicion"] = (input_x, input_y)
        mi_input["Rectangulo"].topleft = (input_x, input_y)

        if pygame.mouse.get_pressed()[0]:
            if mi_input["Rectangulo"].collidepoint(mouse_pos):
                mi_input["Activo"] = True
                mi_input["ColorActual"] = mi_input["ColorActivo"]
            else:
                mi_input["Activo"] = False
                mi_input["ColorActual"] = mi_input["ColorInactivo"]

        # Dibujar input
        dibujar_input(mi_input)


def ejecutar_menu_principal(ventana, estado: dict, mi_input):
    """
    Bucle principal de la lógica del menú.
    Maneja el dibujo de botones, detección de clicks y eventos de teclado para el input.
    """
    # botones_lista = estado["diccionario_botones"]
    mouse_pos = pygame.mouse.get_pos()

    config = obtener_config_menu_actual(estado)
    menu, botones, fuente = config

    botones_creados = dibujar_botones_menu(ventana, mouse_pos, fuente, estado)

    # --- HABILITAR Y DIBUJAR INPUT EN "NUEVA_PARTIDA" CUANDO TOCAN EL BOTÓN ---
    dibujar_input_menu(estado, fuente, ventana, mouse_pos, mi_input)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for boton in botones_creados:
                if boton["rectangulo"].collidepoint(event.pos):
                    if boton["accion"]:
                        boton["accion"]()

        if estado["menu"] == "nueva_partida":
            if event.type == pygame.KEYDOWN and mi_input["Activo"]:
                escribir(mi_input, event)
                estado["nombre"] = mi_input["Texto"]  # Guarda el texto en el estado



