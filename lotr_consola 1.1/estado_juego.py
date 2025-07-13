from preguntas_func import *
from ui_func import *
from manejo_de_archivos import agregar_o_actualizar_perfil

def verificar_game_over(player: dict, perfil: dict, inicio_juego) -> bool:
    continuar = True
    if player["vidas"] == 0:
        continuar = False
        
        _, duracion = calcular_tiempo_jugado(inicio_juego,True)
        perfil["tiempo"] += duracion

        perfil["perdidas"] = perfil["perdidas"] + 1
        perfil["puntaje"] += player["puntos"]
        agregar_o_actualizar_perfil(perfil,'perfil_jugador.json')
        print("GAME OVER " * 50)
    return continuar


def dañar_enemigos(player: dict, vida_enemigo: int):
    vida_enemigo -= player["ataque"]
    return vida_enemigo


def recibir_daño (diccionario, vida_personaje):    
    vida_personaje -= 1
    return vida_personaje

def obtener_puntos_dificultad(diccionario: dict):
    puntos = 30
    if diccionario["dificultad"] == "facil":
            puntos = 10
    elif diccionario["dificultad"] == "media":
        puntos = 20
    return puntos

def calcular_puntaje(diccionario: dict, respuesta: str, player: dict):
    correcta = verificar_respuesta(diccionario, respuesta)
    if correcta:
        player["puntos"] += obtener_puntos_dificultad(diccionario)
    else:
        player["puntos"] -= obtener_puntos_dificultad(diccionario)
    return player["puntos"]


def calcular_danio(diccionario, respuesta: str, player, vida_enemigo):
    correcta = verificar_respuesta(diccionario, respuesta)
    if correcta:
        vida_enemigo = dañar_enemigos(player, vida_enemigo)
    else:
        player["vidas"] = recibir_daño(diccionario, player["vidas"])
    player["puntos"] = calcular_puntaje(diccionario, respuesta, player)
    return player, vida_enemigo


def calcular_vidas_enemigos(enemigo: dict, nivel: int):
    if nivel <= 10:
        dificultad = "facil"
    elif nivel <= 20:
        dificultad = "media"
    else:
        dificultad = "dificil"
    
    if nivel % 10 == 0:
        indice = 1
    else:
        indice = 0
    return enemigo[dificultad][indice]


def cargar_enemigo(nivel: int, enemigo: dict, vida_enemigo: int, perfil: dict, tdah: int, player: dict, inicio_juego):
    if vida_enemigo == 0:
        if nivel >= 30:
            fin_juego(perfil)

            _, duracion = calcular_tiempo_jugado(inicio_juego, True)
            perfil["tiempo"] += duracion
            perfil["puntaje"] += player["puntos"]
            agregar_o_actualizar_perfil(perfil,'perfil_jugador.json')
            exit()
        else:
            if tdah == 1 and nivel == 1:
                nivel += 4
            elif tdah == 1 and nivel > 4:
                nivel += 5
            else:
                nivel += 1
            vida_enemigo = calcular_vidas_enemigos(enemigo, nivel)
    return nivel, vida_enemigo


def solicitar_opcion_y_calcular_danio(diccionario_preguntas: dict, diccionario_player: dict, vida_enemigo: int, tiempo: int):
    opcion_elegida = input_con_timer(tiempo, len(diccionario_preguntas["opciones"]))

    respuesta_elegida = convertir_opcion_elegida_a_str(opcion_elegida, diccionario_preguntas["opciones"])

    player, vida_enemigo = calcular_danio(diccionario_preguntas, respuesta_elegida, diccionario_player, vida_enemigo)
    mostrar_mensaje_respuesta(diccionario_preguntas, respuesta_elegida, diccionario_player)
    return player, vida_enemigo


def calcular_tiempo_dificultad(dificultad: int):
    tiempo = 30
    if dificultad == 1:
        tiempo = 10
    return tiempo


def calcular_tiempo_jugado(inicio: float = None, partida_terminada: bool = False):
    if inicio == None:
        inicio = time.time()

    if partida_terminada:
        duracion = time.time() - inicio
    else:
        duracion = 0

    return inicio, duracion
    

# MANEJAR EL ENEMIGO DESDE EL DICCIONARIO

