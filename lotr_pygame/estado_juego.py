import time
import sys
from preguntas_func import *
from validaciones import *
from manejo_de_archivos import agregar_o_actualizar_perfil
from calculos_funciones import desempaquetar_estado

def verificar_game_over(estado) -> bool:
    """
    Verifica si el jugador se ha quedado sin vidas.
    Retorna True si el jugador tiene vidas (juego continúa), False si no (Game Over).
    """
    diccionario, player = desempaquetar_estado(estado)
    continuar = True
    if player["vidas"] == 0:
        continuar = False
        
        # _, duracion = calcular_tiempo_jugado(inicio_juego,True)
        # perfil["tiempo"] += duracion
        # perfil = estado["perfil_jugador"]
        # perfil["perdidas"] = perfil["perdidas"] + 1
        # perfil["puntaje"] += player["puntos"]
        # agregar_o_actualizar_perfil(perfil,'perfil_jugador.json')
    return continuar


def dañar_enemigos(player: dict, vida_enemigo: int):
    """
    Resta vida al enemigo basándose en el ataque del jugador.
    Retorna la vida restante del enemigo.
    """
    vida_enemigo -= player["ataque"]
    return vida_enemigo


def recibir_daño (diccionario, vida_personaje):
    """
    Resta 1 vida al personaje si responde mal o se acaba el tiempo.
    Retorna la vida restante del personaje.
    """    
    vida_personaje -= 1
    return vida_personaje

def obtener_puntos_dificultad(diccionario: dict):
    """
    Retorna la cantidad de puntos a sumar/restar según la dificultad seleccionada.
    Fácil: 10, Media: 20, Difícil (default): 30.
    """
    puntos = 30
    if diccionario["dificultad"] == "facil":
            puntos = 10
    elif diccionario["dificultad"] == "media":
        puntos = 20
    return puntos

def calcular_puntaje(diccionario: dict, respuesta: str, player: dict):
    """
    Compara la respuesta dada con la correcta.
    Suma o resta puntos al jugador según el resultado.
    Retorna el puntaje actual.
    """
    correcta = verificar_respuesta(diccionario, respuesta)
    if correcta:
        player["puntos"] += obtener_puntos_dificultad(diccionario)
    else:
        player["puntos"] -= obtener_puntos_dificultad(diccionario)
    return player["puntos"]


def calcular_vidas_enemigos(enemigo: dict, nivel: int):
    """
    Determina la vida máxima del enemigo basándose en el nivel actual del juego.
    La dificultad aumenta cada 10 niveles.
    """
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
    """
    Gestiona la progresión de niveles. Si el enemigo muere, aumenta el nivel.
    Si se llega al nivel 30, termina el juego victoriosamente.
    Maneja el salto de niveles especial para el modo TDAH.
    """
    if vida_enemigo == 0:
        if nivel >= 30:
            # fin_juego(perfil)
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
    """
    (Función para consola) Solicita input con timer, verifica respuesta y calcula el daño.
    """
    opcion_elegida = input_con_timer(tiempo, len(diccionario_preguntas["opciones"]))

    respuesta_elegida = convertir_opcion_elegida_a_str(opcion_elegida, diccionario_preguntas["opciones"])

    player, vida_enemigo = calcular_danio(diccionario_preguntas, respuesta_elegida, diccionario_player, vida_enemigo)
    mostrar_mensaje_respuesta(diccionario_preguntas, respuesta_elegida, diccionario_player)
    return player, vida_enemigo


def calcular_tiempo_dificultad(dificultad: int):
    """
    Retorna el tiempo límite para responder según la dificultad numérica.
    """
    tiempo = 30
    if dificultad == 1:
        tiempo = 10
    return tiempo

def formatear_tiempo(tiempo: float):
    """
    Recibe un tiempo en segundos y lo formatea como string 'MM:SS'.
    """
    minutos = int(tiempo // 60)
    segundos = int(tiempo % 60)

    tiempo_formateado = f"{minutos:02d}:{segundos:02d}"
    return tiempo_formateado


def calcular_tiempo_jugado(inicio: float = None, partida_terminada: bool = False):
    """
    Calcula el tiempo transcurrido de juego.
    Si partida_terminada es True, retorna la duración total final.
    """
    if inicio == None:
        inicio = time.time()

    if partida_terminada:
        duracion = time.time() - inicio
    else:
        duracion = 0

    return inicio, duracion
    

# MANEJAR EL ENEMIGO DESDE EL DICCIONARIO

# ESTO NO VA, LO TRAIGO PARA OBVIAR ERROR:
def input_con_timer(timeout, maximo):
    """
    Implementación de input con tiempo límite para consola.
    Muestra una cuenta regresiva y captura teclas numéricas.
    """
    print("")  # Línea para el timer
    start = time.time() # Calcula el tiempo desde que empezo la cuenta
    entrada = ""
    resultado = "Tiempo"
    while True:
        tiempo_pasa = int(timeout - (time.time() - start)) # Le resto el star al tiempo actual, para saber cuantos segundos pasaron y se lo resto al total
        if tiempo_pasa < 0:
            print("\033[F⏰ Tiempo agotado.                 ")
            break

        # Mostrar el timer en la línea anterior
        sys.stdout.write("\0337")      # Guardar cursor
        sys.stdout.write("\033[F")     # Subir una línea
        sys.stdout.write(f"⏳ Tiempo restante: {tiempo_pasa} segundos   \n")
        sys.stdout.write("\0338")      # Restaurar cursor
        sys.stdout.flush()

        # if msvcrt.kbhit(): # Verifica si hay una tecla presionada disponible para leer.
        #     caracter_presionado = msvcrt.getwch() # Lee el carácter presionado sin esperar Enter.
        #     if caracter_presionado == '\r':  # Se fija si el caracter es Enter
        #         print()
        #         resultado = entrada
        #         break  
        #     elif caracter_presionado == '\b':  # Se fija si el caracter es Backspace
        #         entrada = ""
        #         print('\b \b', end='', flush=True) # Borra el caracter en consola

        #     elif validar_input(caracter_presionado):  # Solo permitir números
        #         # COMODINES COMODINES COMODINES COMODINES COMODINES COMODINES 
        #         # if caracter_presionado != "a" and caracter_presionado != "c":
        #         #     caracter_presionado = int(caracter_presionado)
        #         # if caracter_presionado == "a" or caracter_presionado == "c" or 
        #         caracter_presionado = int(caracter_presionado) 
        #         if validar_rango_numerico(caracter_presionado, 1, maximo):
        #             if entrada: # Borrar número anterior si hay
        #                 print('\b \b', end='', flush=True)
        #             entrada = caracter_presionado
        #             print(caracter_presionado, end='', flush=True)

        #     else:
        #         # Ignorar cualquier otro carácter no numérico
        #         pass

        time.sleep(0.05) # Para no saturar le pc se pausa  la consola cada 0.05 seg
    return resultado