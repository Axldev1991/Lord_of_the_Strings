from herramientas import *
from estado_juego import calcular_tiempo_jugado, formatear_tiempo
from preguntas_func import swap
from manejo_de_archivos import leer_json
from herramientas import crear_boton
from botones_funciones import manejo_botones
import sys

def estadisticas(ventana, jugadores, estado, fuente):
    """
    Pantalla de estadísticas. Muestra el Top 10 de mejores puntajes
    y un botón para volver al menú principal.
    """
    ventana.fill("Black")
    
    top_10_ordenados = mayor_puntaje(jugadores)

    y = 100
    mostrar_texto(ventana, "Nombre", fuente, (133, y), (255, 191, 39))
    mostrar_texto(ventana, "Puntaje", fuente, (400, y), (255, 191, 39))
    mostrar_texto(ventana, "Tiempo", fuente, (667, y), (255, 191, 39))
    y += 30
    
    for i in range(len(top_10_ordenados)):
        y += 36
        tiempo = formatear_tiempo(top_10_ordenados[i]["tiempo"])
        mostrar_texto(ventana, top_10_ordenados[i]["nombre"], fuente, (133, y), (255, 191, 39))
        mostrar_texto(ventana, str(top_10_ordenados[i]["puntaje"]), fuente, (400, y), (255, 191, 39))
        mostrar_texto(ventana, str(tiempo), fuente, (667, y), (255, 191, 39))
    
   
    mouse_pos = pygame.mouse.get_pos()
    boton = crear_boton(
        dimension=(230, 30),
        posicion=(290,550), 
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

    pygame.display.update()



def mayor_puntaje(jugadores):
    """
    Filtra los jugadores válidos y retorna una lista con el Top 10
    de mejores puntajes ordenados descendentemente.
    """
    jugadores_lista = jugadores["perfiles"]
    
    jugadores_validos = []
    for jugador in jugadores_lista:
        if jugador["nombre"] != "nuevo":
            jugadores_validos.append(jugador)

    top_10 = []

    for jugador in jugadores_validos:
        if len(top_10) < 10:
            top_10.append(jugador)
        else:
            indice_menor = 0
            for i in range(1, 10):
                if top_10[i]["puntaje"] < top_10[indice_menor]["puntaje"]:
                    indice_menor = i
            
            if jugador["puntaje"] > top_10[indice_menor]["puntaje"]:
                top_10[indice_menor] = jugador

    ordenar_por_puntaje(top_10)

    return top_10

def ordenar_por_puntaje(lista):
    """
    Algoritmo de ordenamiento (Bubble Sort) para ordenar la lista de jugadores
    según su puntaje de forma descendente.
    """
    n = len(lista)
    for i in range(n):
        for j in range(0, n - 1 - i):
            if lista[j]["puntaje"] < lista[j + 1]["puntaje"]:
                swap(lista, j, j + 1)