import json

def formatear_csv(linea):
    campos = []
    campo = ''
    dentro_comillas = False

    for caracter in linea:
        if caracter == '"':
            dentro_comillas = not dentro_comillas
        elif caracter == ',' and not dentro_comillas:
            campos.append(campo) #PODEMOS AGREGAR STRIP
            campo = ''
        else:
            campo += caracter
    campos.append(campo.strip())
    return campos


def es_parametro_en_lista(parametro, lista):
    for elem in lista:
        if parametro == elem:
            return True # UN SOLO RETURN
    return False

def procesar_valor(parametro, valor, array_numeros, str_en_arrays):
    resultado = valor
    if es_parametro_en_lista(parametro, array_numeros):
        resultado = int(valor)
    elif es_parametro_en_lista(parametro, str_en_arrays):
        resultado = valor.split('; ')
    return resultado

def procesar_linea(parametros, linea_formateada, array_numeros, str_en_arrays):
    datos = {}
    for i in range(len(parametros)):
        valor = procesar_valor(parametros[i], linea_formateada[i], array_numeros, str_en_arrays)
        datos[parametros[i]] = valor
    return datos

def leer_csv(ruta_archivo, str_en_arrays=[], array_numeros=[]):
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        preguntas = []
        primera = True
        for linea in archivo:
            if primera:
                parametros = formatear_csv(linea)
                primera = False
            else:
                formateada = formatear_csv(linea)
                datos = procesar_linea(parametros, formateada, array_numeros, str_en_arrays)
                preguntas.append(datos)
        return preguntas

def leer_json(ruta_archivo: str):
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        return json.load(archivo)

def escribir_json(ruta_archivo: str, datos):
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4)


def agregar_o_actualizar_perfil(nuevo_perfil, ruta_archivo):
    datos = leer_json(ruta_archivo)
    perfiles = datos["perfiles"]
    nombre_nuevo = nuevo_perfil["nombre"]
    encontrado = False

    for i in range(len(perfiles)):
        if perfiles[i]["nombre"] == nombre_nuevo:
            perfiles[i] = nuevo_perfil
            encontrado = True
            break

    if not encontrado:
        perfiles.append(nuevo_perfil)

    escribir_json(ruta_archivo, datos) 


def cargar_archivos(ruta_archivo):
    preguntas_lista = leer_csv(ruta_archivo, ['opciones'],['id','puntaje'])
    json_cargado = leer_json("player_status.json")
    player = json_cargado["personaje"][0]
    enemigo = json_cargado["enemigo"][0]
    return preguntas_lista, player, enemigo


def detectar_opcion(opcion: int, nombre: str):
    perfil_cargado = {}
    if opcion == 2:
        perfil_cargado = cargar_perfil(nombre)
    elif opcion == 1:
        perfil_cargado = cargar_perfil("nuevo")
        perfil_cargado["nombre"] = nombre
    return perfil_cargado

def cargar_perfil(nombre: str):
    perfil_cargado = ""
    json_cargado = leer_json("perfil_jugador.json")
    for perfil in json_cargado["perfiles"]:
        if perfil["nombre"] == nombre:
            perfil_cargado = perfil
    return perfil_cargado


def datos_partida(nombre, dificultad: int, tdah: int, niveles_pasados: int = 0, puntaje: int = 0, tiempo: int = 0, partidas_jugadas: int = 0, ganadas: int = 0, perdidas: int = 0):
    print(nombre)
    print(dificultad)
    print(tdah)
    print(niveles_pasados)
    print(puntaje)
    print(tiempo)
    print(partidas_jugadas)
    print(ganadas)
    print(perdidas)


