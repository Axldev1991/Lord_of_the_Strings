# PARA PODER PONERLE ARGUMENTOS A LA FUNCION DEL BOTON
# Y NO SE EJECUTE NI BIEN LA CARGA EN EL BOTON
from manejo_de_archivos import agregar_o_actualizar_perfil, cargar_perfil
from preguntas_func import *
from calculos_funciones import *
from estado_juego import *

def manejo_botones(accion_nombre, estado, clave=None, valor=None, texto=None):
    """
    Clausura (Closure) que devuelve una función 'accion' vinculada a un botón especifico.
    Permite pasar parámetros (como clave/valor para opciones) que se ejecutarán al hacer click.
    """
    def accion():
        if clave is not None:
            globals()[accion_nombre](estado, clave, valor)
        elif estado["menu"] == "botones_ingame":
            globals()[accion_nombre](estado, texto)
        else:
            globals()[accion_nombre](estado)
    return accion

def input_nombre(estado):
    """
    Función placeholder para el input de texto.
    """
    pass

def toggle_opcion(estado, clave, valor):
    """
    Actualiza una clave booleana en el estado global (ej. activar/desactivar sonido).
    """
    estado[clave] = valor

# MENU PRINCIPAL
def nueva_partida(estado):
    estado["menu"] = "nueva_partida"

def cargar_partida(estado):
    estado["menu"] = "cargar_partida"

def ver_puntajes(estado):
    estado["estado_juego"] = 5

def exit_game(estado):
    exit()

# NUEVA PARTIDA
def elegir_dificultad(estado):
    estado["menu"] = "dificultad"


def continuar_accesibilidad(estado):
    estado["menu"] = "accesibilidad"


def comenzar_partida_nueva(estado):
    """
    Valida el nombre ingresado, crea un nuevo perfil de jugador con la configuración seleccionada,
    y cambia el estado del juego para iniciar la partida (estado 2).
    """
    if len(estado["nombre"]) > 1:
        # CREO EL NUEVO PERFIL E INICIO EL JUEGO
        perfil_nuevo = cargar_perfil("nuevo")
        perfil_nuevo["nombre"] = estado["nombre"]
        perfil_nuevo["configuracion"]["dificultad"] = estado["dificultad"]
        perfil_nuevo["configuracion"]["tdah"] = estado["tdah"]
        perfil_nuevo["configuracion"]["daltonismo"] = estado["daltonismo"]
        perfil_nuevo["configuracion"]["autismo"] = estado["autismo"]

        agregar_o_actualizar_perfil(perfil_nuevo,'perfil_jugador.json')

        # CAMBIO ESTADO DE JUEGO
        estado["perfil_jugador"] = perfil_nuevo
        estado["estado_juego"] = 2
    else:
        pass


def volver_al_menu(estado):
    """
    Regresa al menú principal y resetea el estado de juego si es necesario.
    """
    estado["menu"] = "menu_principal"
    if estado["estado_juego"] != 1:
        estado["estado_juego"] = 1

# DIFICULTAD
def seleccionar_dificultad(estado):
    estado["dificultad"] = not estado["dificultad"]

# ACCESIBILIDAD
def seleccionar_tdah(estado):
    estado["tdah"] = not estado["tdah"]

def seleccionar_daltonismo(estado):
    estado["daltonismo"] = not estado["daltonismo"]

def seleccionar_autismo(estado):
    estado["autismo"] = not estado["autismo"]

# CARGAR PARTIDA
def comenzar_partida_cargada(estado):
    """
    Inicia el juego cargando un perfil existente.
    """
    if len(estado["nombre"]) > 1:

        agregar_o_actualizar_perfil('perfil_jugador.json')

        estado["estado_juego"] = 2
    else:
        pass

# EN JUEGO
def obtener_texto_boton(estado, texto):
    """
    Maneja la lógica cuando el usuario selecciona una respuesta en el juego.
    Verifica la respuesta, aplica daño/puntaje, y chequea condiciones de victoria o derrota.
    """
    correcta = verificar_respuesta(estado["pregunta_en_uso"], texto)
    jugador = estado["perfil_jugador"]
    player = estado["player"]
    vida_enemigo = 0
    player, _ = calcular_danio(estado, texto, vida_enemigo)
    estado["cargar"] = True
    estado["tiempo_terminado"] = False
    estado["botones"]["botones_ingame"]["botones"] = []
    continua = verificar_game_over(estado)

    if correcta:
        estado["nivel"] += 1
    
    if estado["nivel"] > 30:
        estado["estado_juego"] = 4

        segundos = estado["tiempo_jugado"]
        _ , duracion = calcular_tiempo_jugado(segundos, True)
        tiempo = formatear_tiempo(duracion)
        estado["tiempo_jugado"] = tiempo

        perfil = estado["perfil_jugador"]

        perfil["ganadas"] += 1
        perfil["puntaje"] += player["puntos"]
        perfil["tiempo"] += duracion
        agregar_o_actualizar_perfil(perfil,'perfil_jugador.json')

    if not continua:
        estado["estado_juego"] = 3

        segundos = estado["tiempo_jugado"]
        _ , duracion = calcular_tiempo_jugado(segundos, True)
        tiempo = formatear_tiempo(duracion)
        estado["tiempo_jugado"] = tiempo

        perfil = estado["perfil_jugador"]

        perfil["perdidas"] += 1
        perfil["puntaje"] += player["puntos"]
        perfil["tiempo"] += duracion
        agregar_o_actualizar_perfil(perfil,'perfil_jugador.json')
    # if correcta:
    #     estado["cargar"] = True
    #     estado["botones"]["botones_ingame"]["botones"] = []
    #     jugador["puntaje"] += 10
    # else:
    #     player["vidas"] -= 10
    #     estado["cargar"] = True
    #     estado["botones"]["botones_ingame"]["botones"] = []