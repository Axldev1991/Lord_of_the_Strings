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


def leer_csv(str_en_arrays: list = [], array_numeros: list = []):
    with open("listado_preguntas.csv", "r", encoding="utf-8") as archivo:
        parametros_dicc = []
        preguntas_listas = []
        primera = True  

        for linea in archivo:
            if primera:
                parametros_dicc = formatear_csv(linea)
                primera = False
            else:
                datos_separados = {}
                linea_formateada = formatear_csv(linea)

                for i in range(len(parametros_dicc)):
                    if parametros_dicc[i] in array_numeros:
                        datos_separados[parametros_dicc[i]] = int(linea_formateada[i])
                    elif parametros_dicc[i] in str_en_arrays:
                        cadena = linea_formateada[i]
                        lista_separada = cadena.split('; ')
                        datos_separados[parametros_dicc[i]] = lista_separada
                    else:
                        datos_separados[parametros_dicc[i]] = linea_formateada[i]

                preguntas_listas.append(datos_separados)

        return preguntas_listas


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


def cargar_archivos():
    preguntas_lista = leer_csv(['opciones'],['id','puntaje'])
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

jason_statam = leer_json("botones.json")

for menu in jason_statam["menu"]:
    for me in menu["texto"]:
        print(me)

