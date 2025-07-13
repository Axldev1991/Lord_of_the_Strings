from validaciones import solicitar_dato
from manejo_de_archivos import *
# from ui_func import opcion_ver_estadisticas_jugadores


def setear_configuracion(ruta_archivo: str):
    print(f"{"":<59}", end="")
    nombre = input("INGRESE SU NOMBRE: ")

    while buscar_perfil(ruta_archivo, nombre):
        print(f"{"":<59}", end="")
        nombre = input("PERFIL EXISTENTE, INGRESE OTRO: ")

    perfil_nuevo = cargar_perfil("nuevo")
    perfil_nuevo["nombre"] = nombre

    perfil_nuevo["configuracion"]["dificultad"] = solicitar_dato("INGRESE DIFICULTAD: facil(0) - dificil(1): ", "ERROR", 0, 1)
    perfil_nuevo["configuracion"]["tdah"] = solicitar_dato("INGRESE ACCESIBILIDAD: No(0) - Yes(1): ", "ERROR", 0, 1)
    return perfil_nuevo


def opcion_setear_configuracion():
    return setear_configuracion("perfil_jugador.json")


def buscar_perfil(ruta_archivo: str, nombres: str) -> bool:
    perfil_econtrado = False
    perfiles = leer_json(ruta_archivo)  
    for perfil in perfiles["perfiles"]:
        if perfil["nombre"] == nombres:
            perfil_econtrado = True
    return perfil_econtrado


def cargar_datos_partida(ruta_archivo: str, nombre: str):
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        perfiles = json.load(archivo)

    if buscar_perfil(ruta_archivo, nombre):        
        for perfil in perfiles["perfiles"]:
            if perfil["nombre"] == nombre: 
                # nivel = perfil["niveles_pasados"]
                perfil_cargado = perfil
                break
    else:
        print(f"{"":<59}", end="")
        print("INCORRECTO O PERFIL INEXISTENTE")
        opcion = solicitar_dato("reintentar? Yes(1) - No(2): ","ERROR", 1, 2)
        match opcion:
            case 1:
                print(f"{"":<59}", end="")
                nombre = input("Ingrese su nombre de perfil: ")
                perfil_cargado = cargar_datos_partida(ruta_archivo, nombre)
            case 2:
                perfil_cargado = opcion_setear_configuracion()
    # return nivel, enemigo_cargado, vida_enemigo
    return perfil_cargado

def opcion_cargar_partida():
    print(f"{"":<59}", end="")
    return cargar_datos_partida(
        ruta_archivo="perfil_jugador.json",
        nombre= input("Ingrese su PERFIL: "))


def ingresar_opcion_menu(valor: int, opciones_menu: list):
    for i in range(len(opciones_menu)):
        if i == valor - 1:
            return opciones_menu[i]()