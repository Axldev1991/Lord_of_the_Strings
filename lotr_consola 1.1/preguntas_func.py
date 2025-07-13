import random
import copy
from os import system
from colorama import Fore,Style


def obtener_id_random(minimo: int, maximo: int, lista_usados: list) -> int:
    # MANEJAR EL CASO EN DONDE SE HAYAN OBTENIDO TODOS LOS IDS
    while True:
        random_id = random.randint(minimo, maximo)
        usado = False

        for ids in lista_usados:
            if random_id == ids:
                usado = True

        if usado == False:
            lista_usados += [random_id]
            return random_id


def buscar_diccionario_por_id(lista_diccionarios: list, num_id: int) -> dict:
    diccionario = None

    for pregunta in lista_diccionarios:
        if pregunta["id"] == num_id:
            diccionario = copy.deepcopy(pregunta)
            break
    return diccionario


def swap(lista, i, j):
    auxiliar = lista[i]
    lista[i] = lista[j]
    lista[j] = auxiliar


def mezclar_lista_opciones(lista: list) -> list:
    lista_mezclada = lista
    longitud = len(lista)

    for i in range(longitud):
        j = random.randint(0, longitud-1)
        swap(lista_mezclada, i, j)
    return lista_mezclada

def recortar_mitad_lista(lista: list, tdah: int, diccionario: dict):
    lista = mezclar_lista_opciones(lista)
    longitud = len(lista)
    if tdah == 1 and longitud > 3:
        nueva_lista = [diccionario["respuesta_correcta"]]
        for i in range(longitud // 2):
            if lista[i] == diccionario["respuesta_correcta"]:
                continue
            else:
                nueva_lista.append(lista[i])
        lista = mezclar_lista_opciones(nueva_lista)
    return lista


def obtener_diccionario_preguntas(lista_diccionarios: list, minimo: int, maximo: int, lista_ids_usados: list, tdah: int) -> list:
    id_num = obtener_id_random(minimo, maximo, lista_ids_usados)
    diccionario = buscar_diccionario_por_id(lista_diccionarios, id_num)

    diccionario["opciones"] = recortar_mitad_lista(diccionario["opciones"], tdah, diccionario)

    return diccionario



def convertir_opcion_elegida_a_str(numero: int|str, lista_mezclada: list) -> str:
    respuesta_elegida = None
    if type(numero) == int:
        indice_buscador = int(numero) - 1

        respuesta_elegida = lista_mezclada[indice_buscador]
    return respuesta_elegida

def convertir_opcion_elegida_a_str(numero: int|str, lista_mezclada: list) -> str:
    respuesta_elegida = None
    if type(numero) == int:
        indice_buscador = int(numero) - 1

        respuesta_elegida = lista_mezclada[indice_buscador]
    else:
        respuesta_elegida = True
    return respuesta_elegida



def verificar_respuesta(diccionario: dict, respuesta: str):
    correcta = False
    if respuesta == diccionario["respuesta_correcta"]:
        correcta = True
    return correcta


def mostrar_mensaje_respuesta(diccionario, respuesta, player):
    correcta = verificar_respuesta(diccionario, respuesta)
    if correcta:
        print(Fore.RED + f"Derrotas a tu enemigo, sin embargo queda un largo camino por delante, ten cuidado..." + Style.RESET_ALL)
    else:
        print(Fore.RED + f"Ten cuidado mortal, tu vida está por agotarse" + Style.RESET_ALL)
