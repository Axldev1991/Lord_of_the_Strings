from preguntas_func import *
from seleccion_assets import efectos_sonido
import time

def desempaquetar_estado(estado):
    """
    Extrae y devuelve de forma cómoda la pregunta actual y el objeto player del estado.
    """
    diccionario = estado["pregunta_en_uso"]
    player = estado["player"]
    return diccionario, player
    

def dañar_enemigos(estado: dict, vida_enemigo: int):
    """
    Calcula y aplica el daño al enemigo actual.
    """
    _, player = desempaquetar_estado(estado)
    vida_enemigo -= player["ataque"]
    return vida_enemigo

def recibir_daño(estado):
    """
    Resta una vida al jugador en el estado.
    """
    _, player = desempaquetar_estado(estado)
    player["vidas"] -= 1

def obtener_puntos_dificultad(estado):
    """
    Devuelve cuántos puntos vale la pregunta actual según la dificultad configurada.
    """
    diccionario, _ = desempaquetar_estado(estado)
    puntos = 30
    if diccionario["dificultad"] == "facil":
            puntos = 10
    elif diccionario["dificultad"] == "media":
        puntos = 20
    return puntos

def calcular_puntaje(estado: dict, respuesta: str):
    """
    Actualiza el puntaje del perfil del jugador sumando o restando puntos.
    """
# def calcular_puntaje(diccionario: dict, respuesta: str, player: dict):
    diccionario, player = desempaquetar_estado(estado)
    correcta = verificar_respuesta(diccionario, respuesta)
    puntos = obtener_puntos_dificultad(estado)
    
    if correcta:
        estado["perfil_jugador"]["puntaje"] += puntos
    else:
        estado["perfil_jugador"]["puntaje"] -= puntos
    
# COMBINAR CON CALCULAR TIEMPO JUGADO
def iniciar_temporizador():
    """
    Retorna la marca de tiempo actual para iniciar el conteo.
    """
    return time.time()

def tiempo_restante(inicio, duracion=31):
    """
    Calcula cuánto tiempo queda restando el tiempo transcurrido a la duración total.
    Retorna el tiempo restante y un booleano indicando si se acabó el tiempo.
    """
    restante = duracion - (time.time() - inicio)
    if restante <= 0:
        return 0, True  # Tiempo agotado
    return restante, False  # Aún queda tiempo

def calcular_danio(estado, respuesta: str, vida_enemigo):
    """
    Coordina la lógica de combate tras una respuesta:
    Verifica respuesta, reproduce sonidos, aplica daño a quien corresponda y actualiza puntaje.
    """
    diccionario = estado["pregunta_en_uso"]
    player = estado["player"]
    correcta = verificar_respuesta(diccionario, respuesta)
    sonido = efectos_sonido()
    estado["inicio_temporizador"] = iniciar_temporizador()
    if correcta:
        vida_enemigo = dañar_enemigos(estado, vida_enemigo)
        sonido["daño_personaje"].play()
    else:
        sonido["daño_enemigo"].play()
        recibir_daño(estado)
    calcular_puntaje(estado, respuesta)
    return player, vida_enemigo
