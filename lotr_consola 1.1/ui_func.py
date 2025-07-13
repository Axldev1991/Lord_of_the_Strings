from colorama import Fore,Style
import msvcrt
import time
import sys
from os import system

from sprites import *
from validaciones import *
from sprites_func import *
from manejo_de_archivos import leer_json
from menu_inicio import *

# ANCHO_CONSOLA = 100
ANCHO_CONSOLA = 140

menu_principal = [
    "Nueva Partida",
    "Cargar Partida",
    "Mostrar Estadísticas",
    "Salir"
]

def imprimir_menu(lista: list):
    system('cls')
    print(f"{"":<59}", end="")
    print(Fore.YELLOW + "THE LORD OF THE STRINGS")
    print("")
    for linea in anillo_ascii.strip('\n').split('\n'):
        espacios = (ANCHO_CONSOLA - len(linea)) // 2
        print(' ' * max(0, espacios) + linea)
    print("")
    contador = 0
    for dato in lista:
        contador += 1
        print(f"{"":<59}", end="")
        print(f"{contador} - {dato}")

def espacios_ui(espacios: int = 3):
    for _ in range(espacios):
        print("")

def vidas_total(vidas: int):
    for i in range(vidas):
        print(Fore.RED + "♥",end="")
    print(""+ Style.RESET_ALL)

def mostrar_puntajes(diccionario: dict, nivel: int, puntos: int, vidas: int):
    print(f"{"":<10}", end="")
    print(Fore.YELLOW +f"Nivel: {nivel:<15}", end="")
    print(f"Puntos: {puntos:<15}", end="")
    print(f"Dificultad: {diccionario["dificultad"]:<53}", end="")
    # print(f"Ayuda: {ayuda:<34}", end="")
    vidas_total(vidas)
    espacios_ui()

def mostrar_vida_enemigo(vida, nivel):
        print(f"{"":79}", end="")
        if nivel == 10:
            print(Fore.YELLOW + f"Balrog: ", end="")
        elif nivel == 20:
            print(Fore.YELLOW + f"Saruman: ", end="")
        elif nivel == 30:
            print(Fore.YELLOW + f"Sauron: ", end="")
        else:
            print(Fore.YELLOW + f"Orco: ", end="")
        vidas_total(vida)


def division_tablero(caracter: str = "—", espacio: bool = True, ancho: int = 20):
    if espacio:
        print(f"{"":<10}" , end="")
    for i in range(ANCHO_CONSOLA-ancho):
        print(Fore.YELLOW + caracter , end="")

    print(""+ Style.RESET_ALL)


def linea_tablero_verticales(nivel, personaje1:bool = False, personaje2:bool = False):
    barra_izquierda = 35
    barra_derecha = 105
    contador = 7  # Cantidad de lineas diagonales

    for j in range(contador):
        for i in range(ANCHO_CONSOLA):

            armar_sprite(mini_frodo,j,i,personaje1)
            if nivel == 10:
                armar_sprite(mini_balrog,j,i,personaje2)
            elif nivel == 20:
                armar_sprite(mini_saruman,j,i,personaje2)
            elif nivel == 30:
                armar_sprite(mini_sauron,j,i,personaje2)
            else:
                armar_sprite(mini_orco,j,i,personaje2)
                

            if i == barra_izquierda:
                print(Fore.GREEN + "/", end="")
            elif i == barra_derecha:
                print("\\", end="")
            else:
                print(" ", end="")
        print(""+ Style.RESET_ALL)
        barra_izquierda -= 1

        # 1 personaje
        # if (j == 1 or j ==2) and personaje1 and not personaje2:
        #     barra_derecha -= 1
        # elif j ==3 and personaje1 and not personaje2:
        #     barra_derecha += 2
        # elif j ==4 and personaje1 and not personaje2:
        #     barra_derecha += 4 

        # 2 personajes
        if nivel == 10:
            if j == 1 and personaje1 and personaje2:
                barra_derecha -= 14
            elif j ==2 and personaje1 and personaje2:
                barra_derecha += 1
            elif j ==3 and personaje1 and personaje2:
                barra_derecha += 3
            elif j ==4 and personaje1 and personaje2:
                barra_derecha += 14
            
            # sin personajes    
            else:
                barra_derecha += 1
        else:
            if j == 1 and personaje1 and personaje2:
                barra_derecha -= 7
            elif j ==2 and personaje1 and personaje2:
                barra_derecha -= 1
            elif j ==3 and personaje1 and personaje2:
                barra_derecha += 2
            elif j ==4 and personaje1 and personaje2:
                barra_derecha += 10
            
            # sin personajes    
            else:
                barra_derecha += 1

def alinear_dos_palabras(palabra1, palabra2):
    total_letras = len(palabra1) + len(palabra2)
    espacios_totales = ANCHO_CONSOLA - total_letras

    espacios_lado = espacios_totales // 3
    espacio_extra = espacios_totales % 3  # si no se divide exacto, lo sumamos a la derecha

    texto = (
        " " * (espacios_lado-1) +
        palabra1 +
        " " * espacios_lado +
        palabra2 +
        " " * ((espacios_lado + espacio_extra)-1)
    )
    print(Fore.YELLOW + "#", end="")
    print(texto, end="")
    print("#" + Style.RESET_ALL)



def mostrar_pregunta(pregunta, lista_opciones: list):
    division_tablero("#",False,0)
    # Para centrar el texto
    espacios_lados = ((ANCHO_CONSOLA - len(pregunta)) // 2) -1

    print(Fore.YELLOW + "#" + " " * espacios_lados + pregunta + " " * espacios_lados + "#")
    division_tablero("#",False,0)

    for i in range(0, len(lista_opciones), 2):
        if i % 2 == 0:
            alinear_dos_palabras(" "," ")

        opcion_1 = f"{i+1} - {lista_opciones[i]}"

        if i+1 < len(lista_opciones):
            opcion_2 = f"{i+2} - {lista_opciones[i+1]}"
        else:
            opcion_2 = " "
        alinear_dos_palabras(opcion_1, opcion_2)

    division_tablero("#",False,0)



def crear_tablero(player_status: dict, vida_enemigo: int, nivel: int, diccionario, personaje1 = False, personaje2 = False):
    espacios_ui(1)
    mostrar_puntajes(nivel= nivel,
                    puntos= player_status["puntos"],
                    diccionario= diccionario,
                    vidas= player_status["vidas"])
    mostrar_vida_enemigo(vida_enemigo, nivel)
    division_tablero()
    linea_tablero_verticales(nivel,personaje1,personaje2)
    division_tablero()
    espacios_ui(1)
    mostrar_pregunta(diccionario["pregunta"], diccionario["opciones"])


def input_con_timer(timeout, maximo):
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

        if msvcrt.kbhit(): # Verifica si hay una tecla presionada disponible para leer.
            caracter_presionado = msvcrt.getwch() # Lee el carácter presionado sin esperar Enter.
            if caracter_presionado == '\r':  # Se fija si el caracter es Enter
                print()
                resultado = entrada
                break  
            elif caracter_presionado == '\b':  # Se fija si el caracter es Backspace
                entrada = ""
                print('\b \b', end='', flush=True) # Borra el caracter en consola

            elif validar_input(caracter_presionado):  # Solo permitir números
                # COMODINES COMODINES COMODINES COMODINES COMODINES COMODINES 
                # if caracter_presionado != "a" and caracter_presionado != "c":
                #     caracter_presionado = int(caracter_presionado)
                # if caracter_presionado == "a" or caracter_presionado == "c" or 
                caracter_presionado = int(caracter_presionado) 
                if validar_rango_numerico(caracter_presionado, 1, maximo):
                    if entrada: # Borrar número anterior si hay
                        print('\b \b', end='', flush=True)
                    entrada = caracter_presionado
                    print(caracter_presionado, end='', flush=True)

            else:
                # Ignorar cualquier otro carácter no numérico
                pass

        time.sleep(0.05) # Para no saturar le pc se pausa  la consola cada 0.05 seg
    return resultado

def fin_juego(perfil: dict):
    system("cls")
    print(Fore.GREEN + f"{"":<7}", end="")
    print(Fore.GREEN + f"{"FELICITACIONES!!!"}" + Style.RESET_ALL)
    print(Fore.YELLOW +"")
    mostrar_dos_sprites(gandalf_ascii, frodo_ascii)
    print(""+ Style.RESET_ALL)
    print(Fore.GREEN + f"{"EL ANILLO HA SIDO DESTRUIDO!!!"}" + Style.RESET_ALL)
    

def formatear_tiempo(tiempo: float):
    minutos = int(tiempo // 60)
    segundos = int(tiempo % 60)

    tiempo_formateado = f"{minutos:02d}:{segundos:02d}"
    return tiempo_formateado


def ver_estadisticas_jugadores(menu: list):
    system("cls")
    jugadores = leer_json('perfil_jugador.json')
    for jugador in jugadores["perfiles"]:
        if jugador["nombre"] == "nuevo":
            print(Fore.RED + f"{'NOMBRE':20}", end="")
            print(f"{'PUNTAJE':<15}", end="")
            print(f"{'GANADAS':^10}", end="")
            print(f"{'PERDIDAS':^10}", end="")
            print(f"{'TIEMPO JUGADO':^20}", end="")
            print(f"{'DIFICULTAD':10}" + Style.RESET_ALL)
            continue
        print(Fore.YELLOW + f"{jugador['nombre']:20}", end="")
        print(f"{jugador['puntaje']:<15}", end="")
        print(f"{jugador['ganadas']:^10}", end="")
        print(f"{jugador['perdidas']:^10}", end="")
        tiempo = formatear_tiempo(jugador['tiempo'])
        print(f"{tiempo:^20}", end="")
        dificultad = jugador['configuracion']['dificultad']
        if dificultad == 0:
            print(f"{"facil":10}" + Style.RESET_ALL)
        else:
            print(f"{"dificil":10}" + Style.RESET_ALL)
    system("pause")
    system("cls")
    

def opcion_ver_estadisticas_jugadores():
    return ver_estadisticas_jugadores(menu_principal)


def llamar_menu_inicio(menu: list, lista_funciones):
    bandera = True
    while bandera:
        imprimir_menu(menu_principal)
        opcion = solicitar_dato("Ingresa una opción: ", "ERROR", 1, len(menu_principal))
        perfil = ingresar_opcion_menu(opcion, lista_funciones)
        if opcion <= 2:
            bandera = False
    return perfil

# ver_estadisticas_jugadores()
lista_opciones = [
    opcion_setear_configuracion,
    opcion_cargar_partida,
    opcion_ver_estadisticas_jugadores,
    exit
]