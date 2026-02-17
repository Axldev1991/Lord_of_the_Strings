import random
import copy


def obtener_id_random(minimo: int, maximo: int, lista_usados: list) -> int:
    """
    Genera un ID aleatorio dentro de un rango que no esté en la lista de usados.
    """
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
    """
    Busca en la lista de preguntas aquella que coincida con el ID especificado.
    Retorna una copia profunda de la pregunta encontrada.
    """
    diccionario = None

    for pregunta in lista_diccionarios:
        if pregunta["id"] == num_id:
            diccionario = copy.deepcopy(pregunta)
            break
    return diccionario


def swap(lista, i, j):
    """
    Intercambia dos elementos de una lista dada sus posiciones i y j.
    """
    auxiliar = lista[i]
    lista[i] = lista[j]
    lista[j] = auxiliar


def mezclar_lista_opciones(lista: list) -> list:
    """
    Mezcla aleatoriamente los elementos de una lista (shuffle manual).
    """
    lista_mezclada = lista
    longitud = len(lista)

    for i in range(longitud):
        j = random.randint(0, longitud-1)
        swap(lista_mezclada, i, j)
    return lista_mezclada

def recortar_mitad_lista(lista: list, tdah: bool, diccionario: dict):
    """
    Si el modo TDAH está activo, reduce las opciones a solo 2 (la correcta y una random).
    Esto facilita la elección para el usuario.
    """
    lista = mezclar_lista_opciones(lista)
    print(lista)
    longitud = len(lista)
    if tdah and longitud > 3:
        nueva_lista = [diccionario["respuesta_correcta"]]
        for i in range(longitud // 2):
            if lista[i] == diccionario["respuesta_correcta"]:
                continue
            else:
                if len(nueva_lista) == 2:
                    break
                else:
                    nueva_lista.append(lista[i])
        lista = mezclar_lista_opciones(nueva_lista)
    return lista


def obtener_diccionario_preguntas(lista_diccionarios: list, minimo: int, maximo: int, lista_ids_usados: list, tdah: bool) -> list:
    """
    Selecciona una pregunta aleatoria nueva, y prepara sus opciones (mezclar y recortar si es necesario).
    """
    id_num = obtener_id_random(minimo, maximo, lista_ids_usados)
    diccionario = buscar_diccionario_por_id(lista_diccionarios, id_num)

    diccionario["opciones"] = recortar_mitad_lista(diccionario["opciones"], tdah, diccionario)

    return diccionario


def verificar_respuesta(diccionario: dict, respuesta: str):
    """
    Compara la respuesta elegida con la respuesta correcta almacenada en la pregunta.
    """
    correcta = False
    if respuesta == diccionario["respuesta_correcta"]:
        correcta = True
    return correcta
