import pygame
import sys
from intro import *
from herramientas import *
from ingame import *
from menu import *
from menu_inicio import *
from manejo_de_archivos import *
from menu_inicio import crear_input
from game_over import game_over
from felicitaciones import felicitaciones
from estadisticas import estadisticas
from seleccion_assets import musica_seleccionada


def main() -> None:
    """
    Función principal del juego.
    Inicializa Pygame, carga la configuración y ejecuta el bucle principal (Game Loop).
    Gestiona la transición entre las diferentes pantallas (intro, menú, juego, game over, estadísticas).
    """   
    pygame.init()

    botones = leer_json('botones.json')
    archivos = cargar_archivos('listado_preguntas.csv')
    jugadores = leer_json('perfil_jugador.json')
    inicio, _ = calcular_tiempo_jugado()   

    # CONFIGURACIÓN
    VENTANA = cargar_ventana()

    # MOVER DE ACA
    mi_input = crear_input(
        ventana=VENTANA,
        fuente=("consola", 20),
        color_activo="White",
        color_inactivo="Grey",
        posicion=(390, 300),
        dimension=(130, 30)
    )

    fuente = cargar_fuente()
    icono = carga_icono()

    # BUCLE PRINCIPAL
    clock = pygame.time.Clock()
    flag_run = True
    musica_empezada = False
    alpha = 0
    fondo_dibujado = False

    # MANEJA LOS ESTADOS ACTUALES DEL JUEGO, MENU Y OPCIONES
    estado_global = {
        "estado_juego": 0,
        "botones": botones,
        "nivel": 1,
        "tiempo_jugado": inicio,
        "menu": "menu_principal",
        "nombre": "",
        "releer_puntajes": False,
        "dificultad": False, # True es Facil
        "tdah": False,
        "daltonismo": False,
        "autismo": False,
        "lista_ids": [],
        "cargar": True,
        "musica_actual": None,
        "tiempo_terminado": False,
    }


    while flag_run:
        musica_seleccionada(estado_global)

        #PRESENTACIÓN
        alpha, musica_empezada, fondo_dibujado, musica_terminada = presentacion(
            VENTANA, fuente, alpha, musica_empezada, fondo_dibujado
        )

        if estado_global["estado_juego"] == 1:
            menu(VENTANA)
            ejecutar_menu_principal(VENTANA, estado_global, mi_input)
        
        elif estado_global["estado_juego"] == 2 and len(estado_global["nombre"]) > 1:
            ingame(VENTANA, estado_global, archivos)

        elif estado_global["estado_juego"] == 3 and len(estado_global["nombre"]) > 1:
            game_over(VENTANA, estado_global, fuente)

        elif estado_global["estado_juego"] == 4 and len(estado_global["nombre"]) > 1:
            felicitaciones(VENTANA, estado_global, fuente)

        elif estado_global["estado_juego"] == 5:
            if estado_global["releer_puntajes"]:
                jugadores = leer_json('perfil_jugador.json')
                estado_global["releer_puntajes"] = False
            estadisticas(VENTANA, jugadores, estado_global, fuente)

        # Para iniciar el juego después de la intro, si querés:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                flag_run = False
            if musica_terminada and evento.type == pygame.KEYDOWN:
                estado_global["estado_juego"] = 1
            

        pygame.display.update()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    sys.exit(main())