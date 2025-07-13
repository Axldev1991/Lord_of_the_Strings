import sys
from os import system
import time
from ui_func import *
from preguntas_func import *
from validaciones import *
from manejo_de_archivos import *
from estado_juego import *
from menu_inicio import *


def main() -> None:    
    perfil = llamar_menu_inicio(menu_principal, lista_opciones)

    system("cls")

    preguntas_lista, player, enemigo = cargar_archivos()

    lista_ids_usados = []    
    vida_enemigo = 0
    nivel = perfil["niveles_pasados"]
    player["puntos"] = perfil["puntaje"]
    tdah = perfil["configuracion"]["tdah"]
    dificultad = perfil["configuracion"]["dificultad"]
    tiempo = calcular_tiempo_dificultad(dificultad)

    inicio, _ = calcular_tiempo_jugado()

    while verificar_game_over(player, perfil, inicio):

        diccionario_en_juego = obtener_diccionario_preguntas(preguntas_lista, 1, len(preguntas_lista), lista_ids_usados, tdah)

        nivel, vida_enemigo = cargar_enemigo(nivel, enemigo, vida_enemigo, perfil, tdah, player, inicio)

        crear_tablero(player_status= player,
                    vida_enemigo= vida_enemigo,
                    nivel= nivel,
                    diccionario= diccionario_en_juego,
                    personaje1= True,
                    personaje2= True)

        player, vida_enemigo = solicitar_opcion_y_calcular_danio(diccionario_en_juego, player, vida_enemigo, tiempo)

        print(Fore.GREEN + f"¿Sabias que?: {diccionario_en_juego["comentario"]}" + Style.RESET_ALL)

        system("pause")
        system("cls")


if __name__ == "__main__":
    sys.exit(main())