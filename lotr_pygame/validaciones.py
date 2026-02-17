def validar_input(dato: any):
    """Valida que una dato se encuentre dentro de una lista.

    Args:
        dato (any): Dato a validar.
        cadena (list): Lista a buscar el dato.

    Returns:
        bool: True si el dato se encuentra dentro de la lista (False caso contrario).
    """
    cadena = "1234567890"
    bandera_valido = True
    if len(dato) == 0:
        bandera_valido = False
    for i in range(len(dato)):
        bandera_encontrado = False
        for j in range(len(cadena)):
            if dato[i] == cadena[j]:
                bandera_encontrado = True
                break
        if bandera_encontrado == False:
            bandera_valido = False
            break            
    return bandera_valido

def validar_rango_numerico(numero: int, minimo: int, maximo: int):
    """Valida que un dato entero se encuentre entre dos valores enteros (inclusive)

    Args:
        numero (int): Numero a validar
        minimo (int): Límite inferior.
        maximo (int): Límite superior.

    Returns:
        bool: True si el dato se encuentre dentro del rango (False caso contrario).
    """
    retorno = False
    if numero >= minimo and numero <= maximo:
        retorno = True
    return retorno


def convertir_dato(dato: any, tipo_dato) -> int|float|str:
    """
    Intenta convertir un dato al tipo especificado.
    """
    dato = tipo_dato(dato)
    return dato

def solicitar_dato(mensaje: str, mensaje_error: str, minimo: int, maximo: int) -> any:
    """Solicita al usuario el ingreso de un dato, imprimiendo un mensaje o un mensaje de error en caso que el dato no se valide respecto de los parámetros, y valida en caso necesario.

    Args:
        mensaje (str): Mensaje para solicitar el ingreso al usuario.
        mensaje_error (str): Mensaje de error en caso de que no se valida el dato ingresado.
        minimo (int): Límite inferior (para la solicitud de datos numéricos).
        maximo (int): Límite superior (para la solicitud de datos numéricos)
        tipo_dato (str): Indica que tipo de dato estamos solicitando al usuario para hacer las validaciones correspondientes.

    Returns:
        any: Devuelve el dato y el tipo de dato solicitado al usuario.
    """
    cadena = "1234567890"
    bandera = True
    while bandera:
        print(f"{"":<59}", end="")
        dato = input(mensaje)
        validacion = validar_input(dato)
        if validacion:            
            nuevo_dato = int(dato)
            validar_rango = validar_rango_numerico(nuevo_dato, minimo, maximo)
            if validar_rango:
                retorno = nuevo_dato
                bandera = False            
        mensaje = mensaje_error
    return retorno